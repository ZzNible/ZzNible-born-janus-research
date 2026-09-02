# Parent Dirac test for the reciprocal Born readout

**Date:** 2026-09-02

This pass performs the first parent-Hamiltonian/Dirac test of the current reciprocal Born/Yamabe candidate

\[
q_- = u^8 q,
\qquad
N_-=-u^{-4}N,
\qquad
\beta_-^i=\beta^i,
\]

with `u[q,K]` determined by

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0.
\]

The main conclusion is positive but local: the construction preserves a single scalar lapse multiplier, the scalar foliation pair remains second-class near the flat weak-field branch by elliptic stability, and the TT momentum Hessian receives no direct matter correction from the readout because `u` depends on the momentum only through the trace `K`. Thus the two local gravitational DOF survive perturbatively near Minkowski. The remaining nontrivial dynamics is concentrated in the constrained scalar/pressure reaction.

All important statements use the project status vocabulary.

---

## 1. Parent scalar Hamiltonian remains linear in one lapse

Take two matter sectors with ordinary positive Hamiltonian densities in their own physical ADM geometries. With the signed antichronous lapse readout

\[
N_-=-u^{-4}N,
\]

the parent scalar generator has the schematic form

\[
\boxed{
H[N]
=\int d^3x\,N\,\mathcal C_B
}
\]

with

\[
\boxed{
\mathcal C_B
=\mathcal H_G[q,\pi]
+\mathcal H_+^{m}[q,\psi_+,p_+]
-u^{-4}\mathcal H_-^{m}[u^8q,\psi_-,p_-].
}
\]

The precise overall orientation convention can flip all three signs simultaneously, but there is only one parent lapse factor `N`.

Status: `PROVED_HERE`.

Because `u` is an instantaneous functional of `(q,K)` and does not depend on `N`, variation with respect to the single parent lapse gives

\[
\boxed{\mathcal C_B\approx0}
\]

rather than an algebraic equation determining `N`.

Status: `PROVED_HERE`.

Thus the rank-loss problem previously found for nonlinear lapse parametrizations such as `N_\pm=e^{\pm\alpha}` does not occur here.

Status: `PROVED_HERE`.

---

## 2. Spatial Diff remains first-class

The Yamabe midpoint equation is spatially natural, hence `u[q,K]` transforms as a scalar under the single parent spatial Diff group.

Therefore

\[
u^{-4}\mathcal H_-^m[u^8q]
\]

is a scalar density if the minus matter fields transform under the same diagonal spatial Diff action.

Consequently

\[
\boxed{
\{D[\xi],\mathcal C_B[N]\}
=\mathcal C_B[\mathcal L_\xi N].
}
\]

Status: `PROVED_HERE`.

The three momentum constraints remain first-class and generate one diagonal spatial Diff group.

Status: `PROVED_HERE`.

No `Diff_+ x Diff_-` is introduced.

---

## 3. Exact variation of the midpoint field

Let

\[
\mathcal Y(q,K,u)
=-8\Delta_q u+R[q]u+\frac23K^2u^5.
\]

The derivative with respect to `u` is

\[
\boxed{
L_Y
=-8\Delta_q+R[q]+\frac{10}{3}K^2u^4.
}
\]

Where `L_Y` is invertible with the chosen boundary conditions,

\[
\boxed{
\delta u
=-L_Y^{-1}\left(
D_q\mathcal Y[\delta q]
+\frac43Ku^5\delta K
\right).
}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
D_Ku[\delta K]
=-L_Y^{-1}\left(\frac43Ku^5\delta K\right).
}
\]

In particular,

\[
\boxed{D_Ku|_{K=0}=0.}
\]

Status: `PROVED_HERE`.

---

## 4. The only momentum dependence is through the trace channel

In ADM variables

\[
K=-8\pi G\frac{\pi}{\sqrt q}
\]

with `pi=q_ij pi^{ij}` in the fixed convention.

Thus at fixed `q`, for every TT momentum variation,

\[
\boxed{\delta\pi^{ij}=\delta\pi_{TT}^{ij}
\quad\Longrightarrow\quad
\delta K=0.}
\]

Therefore

\[
\boxed{
D_\pi u[\delta\pi_{TT}]=0
}
\]

and hence

\[
\boxed{
D_\pi q_-[\delta\pi_{TT}]=0,
\qquad
D_\pi N_-[\delta\pi_{TT}]=0.
}
\]

Status: `PROVED_HERE` exactly at fixed `q`.

This is stronger than the previous quadratic-jet statement: the current candidate contains no explicit TT-momentum channel at any order.

---

## 5. No direct matter correction to the TT momentum Hessian

Let

\[
\mathcal M_-:=u^{-4}\mathcal H_-^m[u^8q,\psi_-,p_-].
\]

For fixed `(q,psi_-,p_-)`, its first and second derivatives with respect to a pure TT momentum direction vanish:

\[
\boxed{
D_\pi\mathcal M_-[\delta\pi_{TT}]=0,
}
\]

\[
\boxed{
D_\pi^2\mathcal M_-[\delta\pi_{TT},\delta\pi_{TT}]=0.
}
\]

Status: `PROVED_HERE`.

Therefore the direct TT momentum kinetic Hessian of the parent scalar constraint is exactly the GR one:

\[
\boxed{
\frac{\delta^2\mathcal C_B}{\delta\pi_{TT}\delta\pi_{TT}}
=
\frac{\delta^2\mathcal H_G}{\delta\pi_{TT}\delta\pi_{TT}}
}
\]

at fixed configuration and matter variables.

Status: `PROVED_HERE`.

Thus the arbitrary-pressure KG instability previously found for a generic `B[pi_TT,pi_TT]` readout is absent in this candidate.

Status: `PROVED_HERE`.

This does not by itself prove the full reduced Hamiltonian is globally positive; it proves only absence of this direct TT kinetic failure mode.

---

## 6. Explicit canonical KG scaling under the minus readout

For one canonical Klein-Gordon field on a spatial metric `q`, split the positive bare Hamiltonian density as

\[
\mathcal H_{KG}
=A+B+C,
\]

with

\[
A=\frac{p_\phi^2}{2\sqrt q},
\qquad
B=\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi,
\qquad
C=\frac{\sqrt q}{2}m^2\phi^2.
\]

Under

\[
q_-=u^8q,
\]

one has

\[
\sqrt{q_-}=u^{12}\sqrt q,
\qquad
q_-^{ij}=u^{-8}q^{ij}.
\]

Hence the bare minus KG density becomes

\[
\mathcal H_{KG}^-[u^8q]
=u^{-12}A+u^4B+u^{12}C.
\]

Multiplying by the lapse factor `u^{-4}` gives the parent scalar contribution

\[
\boxed{
\mathcal M_-^{KG}
=u^{-16}A+B+u^8C.
}
\]

Status: `PROVED_HERE`.

A notable consequence is that the spatial-gradient energy `B` is exactly invariant under the combined reciprocal spatial/lapse scaling, whereas canonical momentum energy and mass-potential energy scale with opposite powers.

Status: `PROVED_HERE`.

This is the first explicit universal pressure-sector law generated by the current candidate; it is not the published Janus radiative prescription.

Status: `PROVED_HERE` for the candidate, `SOURCE_JANUS` remains distinct for the published radiation law.

---

## 7. Scalar momentum reaction

The only gravitational momentum reaction from the minus matter term comes through `K`:

\[
D_\pi\mathcal M_-
=
\frac{\partial\mathcal M_-}{\partial u}
D_Ku\,D_\pi K.
\]

Status: `PROVED_HERE` schematically; the adjoints are understood in the spatially nonlocal elliptic pairing.

Since

\[
D_Ku=O(K)
\]

near `K=0`, the new momentum reaction vanishes at the maximal flat vacuum to first order in `K`.

Status: `PROVED_HERE`.

Thus no new linear momentum degree of freedom appears around Minkowski.

Status: `PROVED_HERE`.

The reaction lives entirely in the trace/scalar momentum channel selected by the physical foliation.

Status: `PROVED_HERE`.

---

## 8. Scalar Dirac matrix

Take the preferred-foliation condition

\[
\boxed{\chi(x)=K(x)-\tau(t)\approx0}
\]

with the CMC condition understood as removing the nonconstant part of `K` and fixing the homogeneous value by `tau(t)`.

The scalar pair is

\[
(\mathcal C_B,\chi).
\]

In GR, the operator

\[
\Delta_D:=\{\chi,\mathcal H_G[N]\}
\]

has elliptic principal part

\[
\boxed{-\Delta N}
\]

(up to the standard nonzero normalization coefficient).

Status: `KNOWN_THEOREM`.

The Born/Yamabe matter correction changes this operator through the `q` and `K` dependence of `u`. The variation `D_qu` has the form

\[
-L_Y^{-1}D_q\mathcal Y.
\]

Here `D_q\mathcal Y` is a differential operator of order at most two in `delta q`, while `L_Y^{-1}` has order `-2`. Therefore `D_qu` is pseudodifferential of order at most zero in the elliptically regular branch.

Status: `PROVED_HERE` by principal-order counting.

Similarly the `K` reaction contains `L_Y^{-1}` and is lower order with respect to the lapse-fixing principal Laplacian.

Status: `PROVED_HERE`.

Hence the full scalar Dirac operator has the form

\[
\boxed{
\{\chi,\mathcal C_B[N]\}
=
-c\Delta N+\mathcal P_{\le0}N
}
\]

with `c != 0` on the GR branch and `mathcal P_{<=0}` a local/nonlocal lower-order perturbation.

Status: `PROVED_HERE` at the level of principal symbol.

Therefore ellipticity is preserved.

Status: `PROVED_HERE`.

---

## 9. Local invertibility near Minkowski

At zero matter and flat-slice Minkowski,

\[
q=\delta,
\qquad
K=0,
\qquad
u=1,
\]

the Born/Yamabe correction vanishes and the scalar Dirac operator reduces to the already studied maximal-slicing GR operator

\[
\boxed{-\Delta}
\]

with the chosen asymptotic normalization.

Status: prior/current `PROVED_HERE`.

On the standard weighted asymptotically-flat spaces after removing the constant zero mode by `N->1` boundary normalization, `-Delta` is invertible in the relevant local class.

Status: `KNOWN_THEOREM`.

By bounded/Fredholm perturbation stability, for sufficiently small gravitational and matter data the full operator remains invertible.

Status: `KNOWN_THEOREM` + application `PROVED_HERE`.

Consequently the scalar pair `(C_B,chi)` remains second-class on an open neighbourhood of Minkowski.

\[
\boxed{\text{local scalar constraint rank is preserved}.}
\]

Status: `PROVED_HERE`.

---

## 10. Local gravitational DOF count

The gravitational phase space has twelve local canonical dimensions `(q_ij,pi^{ij})`.

The three spatial momentum constraints are first-class and remove six phase-space dimensions. The scalar constraint and physical foliation condition form one second-class pair and remove two more.

Therefore

\[
\boxed{
N_{DOF}^{grav}
=\frac{12-6-2}{2}=2.
}
\]

Status: `PROVED_HERE` locally on the elliptically regular branch.

Thus the reciprocal Born/Yamabe matter coupling does not reintroduce a third scalar graviton near Minkowski.

Status: `PROVED_HERE`.

---

## 11. Dirac bracket of TT variables at leading order

At the flat reference point, the TT York variables commute with the linearized CMC condition:

\[
\{q_{TT},\chi\}_0=0,
\qquad
\{\pi_{TT},\chi\}_0=0.
\]

Status: `PROVED_HERE` in the linear York decomposition.

Therefore the correction term in the Dirac bracket

\[
\{A,B\}_D
=\{A,B\}
-\{A,\Phi_a\}(\Delta^{-1})^{ab}\{\Phi_b,B\}
\]

vanishes at leading quadratic order for TT observables.

Status: `PROVED_HERE`.

Thus the reduced quadratic TT symplectic structure and positive GR kinetic term remain unchanged.

Status: `PROVED_HERE`.

Nonlinear TT/scalar mixing through the York decomposition remains to be checked beyond leading order.

Status: `CONJECTURE` / open.

---

## 12. What has *not* been proved

The following stronger statements are **not** established by this pass:

- global invertibility of the scalar Dirac operator for arbitrarily large matter pressure;
- global boundedness of the reduced Hamiltonian;
- absence of nonlinear gradient instabilities in the constrained scalar sector;
- exact preservation of the candidate under time evolution beyond the definition of the readout;
- quantum unitarity/vacuum stability.

Status of all these: `CONJECTURE` / open.

In particular, the current success is a **local classical constraint result**, not a QFT result.

---

## 13. Updated frontier

The immediate ghost/constraint-rank failure that killed several earlier candidates is absent near Minkowski. The next decisive calculation is therefore the constrained scalar response on a nonzero-pressure background.

The highest-value next test is:

1. choose a homogeneous or weakly inhomogeneous canonical KG background;
2. compute the lower-order correction `P_{<=0}` in the CMC lapse-fixing operator explicitly from
   \[
   \mathcal M_-^{KG}=u^{-16}A+B+u^8C;
   \]
3. determine whether the scalar Dirac operator can cross zero for physically admissible positive-energy KG data;
4. compute the reduced scalar contribution after solving `(C_B,chi)` and test whether it can induce a negative TT/gradient energy indirectly;
5. if locally stable, move next to the first nonlinear TT-scalar coupling and only then to QFT.

The candidate remains

\[
\boxed{\texttt{CONJECTURE}}
\]

as a full completion, but its local two-DOF Dirac structure is now

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the stated elliptic-small-data hypotheses.
