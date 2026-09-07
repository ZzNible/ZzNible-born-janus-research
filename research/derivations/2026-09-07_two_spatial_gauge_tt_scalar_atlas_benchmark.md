# Two-spatial-gauge TT--scalar atlas benchmark

**Date:** 2026-09-07

## Purpose

The previous gauge-atlas note showed abstractly that a genuine one-parent Born--Janus readout must glue across regular FP slices.  This note performs the first explicit two-chart calculation on the already-used nonparallel TT--scalar benchmark.

The comparison is deliberately limited to the **spatial gauge** while keeping the same time-symmetric normal slice.  It therefore does not yet test the full normal/CMC gauge atlas.  Its purpose is to verify the second-order overlap law concretely and to identify which parts of the mixed common correction are gauge representative rather than independent physical data.

The result is a clean PASS:

1. the bare mixed scalar-curvature source changes between spatial-harmonic and conformal+TT gauges exactly by the linear curvature of the required second-order gauge term `L_eta t`;
2. the full mixed Hamiltonian-constraint equation is therefore gauge-covariant;
3. a mixed common correction that has zero TT projection in the harmonic chart acquires a **nonzero TT coefficient** in the conformal+TT chart;
4. that TT coefficient is fixed completely by the nonlinear gauge transition and carries no new homogeneous TT datum.

This gives an explicit warning for all future Layer-II tests: a raw second-order TT coefficient is not itself atlas-invariant.

---

## 1. Common flat TT--scalar data

Work on a flat time-symmetric spatial slice

\[
q_{ij}^{(0)}=\delta_{ij},
\qquad
K_{ij}^{(0)}=0.
\]

Take a TT Fourier mode with wavevector along `z`,

\[
\boxed{
t_{ij}=T_{ij}e^{ikz},
}
\]

with

\[
T_{ij}=
\begin{pmatrix}
a&b&0\\
b&-a&0\\
0&0&0
\end{pmatrix},
\qquad
\partial^it_{ij}=0,
\qquad
\operatorname{tr}t=0.
\]

Take a scalar Fourier mode

\[
\Psi_\ell e^{i\ell\cdot x},
\qquad
\ell^2\neq0.
\]

Let

\[
\boxed{Q:=T_{AB}\ell_A\ell_B,}
\]

where `A,B` are transverse to the TT wavevector, i.e. `x,y`.

The total mixed momentum is

\[
\boxed{p=k\hat z+\ell.}
\]

All inverse Laplacians below use the same nonzero-mode boundary prescription as the preceding mixed-curvature calculation.

---

## 2. Chart H: spatial-harmonic scalar representative

The spatial-harmonic scalar representative used previously is

\[
\boxed{
s^{H}_{ij}
=2\Psi_\ell
\left(\delta_{ij}+\frac{\ell_i\ell_j}{\ell^2}\right)e^{i\ell\cdot x}.
}
\]

It obeys

\[
\partial^js^H_{ij}-\frac12\partial_i s^H=0.
\]

Status: previous `PROVED_HERE`.

The previously derived mixed bare scalar-curvature coefficient is

\[
\boxed{
R_{TH}^{(2)}
=-\Psi_\ell Q
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
\,e^{ip\cdot x}.
}
\]

Status: previous `PROVED_HERE`.

A convenient scalar-harmonic mixed common correction is

\[
\boxed{
c^H_{ij}
=2\chi_H
\left(\delta_{ij}+\frac{p_ip_j}{p^2}\right),
\qquad
\chi_H=-\frac{R_{TH}^{(2)}}{4p^2}.
}
\]

Then

\[
R^{(1)}[c^H]=-R_{TH}^{(2)}.
\]

Status: previous `PROVED_HERE`.

Because the tensor `delta+pp/p^2` has vanishing TT projection with respect to `p`,

\[
\boxed{P_{TT}^{(p)}c^H=0.}
\]

Status: `PROVED_HERE` by direct TT projection.

---

## 3. Chart C: conformal+TT spatial gauge

Choose instead the scalar representative

\[
\boxed{
s^C_{ij}=2\Psi_\ell\delta_{ij}e^{i\ell\cdot x}.}
\]

This is related to the harmonic representative by a first-order spatial diffeomorphism.

Let `E` satisfy

\[
\Delta E=\Psi_\ell e^{i\ell\cdot x},
\]

and define

\[
\boxed{\eta_i=-\partial_iE.}
\]

In Fourier form,

\[
\boxed{
\eta_i
= i\frac{\ell_i}{\ell^2}\Psi_\ell e^{i\ell\cdot x}.
}
\]

Then

\[
\boxed{
s^C=s^H+\mathcal L_\eta\delta.}
\]

Status: `PROVED_HERE`.

Thus H and C are two spatial-gauge representatives of the same first-order scalar physical data.

---

## 4. Second-order gauge term acting on the TT mode

The gauge transformation acts on the first-order TT metric and therefore generates a mixed second-order term

\[
\boxed{\mathcal L_\eta t.}
\]

Since `T_{zi}=0`, direct Fourier evaluation gives

\[
\boxed{
(\mathcal L_\eta t)_{ij}
=-\frac{\Psi_\ell}{\ell^2}
\left[
 k\ell_z T_{ij}
 +\ell_i(T\ell)_j
 +\ell_j(T\ell)_i
\right]
e^{ip\cdot x}.
}
\]

Status: `PROVED_HERE` by the Lie-derivative formula.

Its linearized scalar curvature is

\[
\boxed{
R^{(1)}[\mathcal L_\eta t]
=-\Psi_\ell Q
\frac{2k^2+k\ell_z}{\ell^2}
\,e^{ip\cdot x}.
}
\]

Status: `PROVED_HERE` by substituting into

\[
R^{(1)}[r]
=\partial_i\partial_jr_{ij}-\Delta r.
\]

---

## 5. Bare mixed curvature in conformal gauge

Diffeomorphism covariance of the scalar curvature gives, at the mixed order,

\[
\boxed{
R_{TC}^{(2)}
=R_{TH}^{(2)}
-R^{(1)}[\mathcal L_\eta t],
}
\]

because the first-order TT scalar curvature vanishes,

\[
R_T^{(1)}=0.
\]

Status: `PROVED_HERE` as the second-order Taylor identity of `R[phi^*q]=phi^*R[q]`.

Substituting Sections 2 and 4 gives the striking simplification

\[
\boxed{
R_{TC}^{(2)}
=-2\Psi_\ell Q\,e^{ip\cdot x}.
}
\]

Status: `PROVED_HERE`.

Thus the complicated harmonic-gauge factor

\[
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
\]

is not itself gauge invariant.  Its change is exactly compensated by the second-order tensor gauge term `L_eta t`.

---

## 6. Conformal scalar common correction

In the conformal+TT chart, choose the scalar normal representative

\[
\boxed{
c^{C,S}_{ij}=2\chi_C\delta_{ij},}
\]

with

\[
R^{(1)}[2\chi\delta]=-4\Delta\chi.
\]

For the Fourier mode `p`, the Hamiltonian constraint gives

\[
\boxed{
\chi_C
=-\frac{R_{TC}^{(2)}}{4p^2}
=\frac{\Psi_\ell Q}{2p^2}e^{ip\cdot x}.
}
\]

Hence

\[
\boxed{
c^{C,S}_{ij}
=\frac{\Psi_\ell Q}{p^2}\delta_{ij}e^{ip\cdot x}.
}
\]

Status: `PROVED_HERE`.

The tensor

\[
\boxed{
c^{H}+\mathcal L_\eta t-c^{C,S}}
\]

has zero linearized scalar curvature and therefore lies, for `p!=0`, in the sum of the spatial pure-gauge and TT subspaces.

Status: `PROVED_HERE`.

---

## 7. General TT transition formula

Because `c^H` and `c^{C,S}` have zero TT projection with respect to the total momentum `p`, the TT coefficient required in the conformal+TT chart is simply

\[
\boxed{
 c^{C,TT}
 =P_{TT}^{(p)}(\mathcal L_\eta t).
}
\]

Status: `PROVED_HERE`.

This is an important structural result.  A zero-TT common representative in chart H does **not** remain zero-TT after nonlinear gauge transport.

The generated TT term is completely fixed by first-order physical data and the overlap gauge transformation.  It is not a new homogeneous TT datum.

Status: `PROVED_HERE`.

---

## 8. Explicit orthogonal real/Fourier witness

Take the simple plus-polarized orthogonal case

\[
\boxed{
T_{ij}=A\,\operatorname{diag}(1,-1,0),
\qquad
\ell=(\ell,0,0),
\qquad
k\neq0,
\quad \ell\neq0.
}
\]

For one Fourier component define

\[
\boxed{F:=A\Psi_\ell e^{i(\ell x+kz)}.}
\]

Let

\[
K^2=k^2+\ell^2,
\qquad
u:=\frac{\ell}{K},
\qquad
v:=\frac{k}{K}.
\]

Then

\[
\boxed{R_{TH}^{(2)}=-2K^2F,}
\]

while

\[
\boxed{R_{TC}^{(2)}=-2\ell^2F.}
\]

Status: `PROVED_HERE`.

The harmonic common representative is

\[
\boxed{
c^H
=F\left(I+n\otimes n\right),
\qquad
n=(\nu,0,v),
}
\]

and the first gauge reaction is

\[
\boxed{
\mathcal L_\eta t
=-2F\,e_x\otimes e_x.
}
\]

The conformal scalar common part is

\[
\boxed{
c^{C,S}=\nu^2F\,I.}
\]

Status: `PROVED_HERE`.

Choose transverse unit vectors relative to the total momentum `n`,

\[
\boxed{
e_1=(v,0,-\nu),
\qquad
e_2=(0,1,0).
}
\]

Then the required TT term is purely plus polarized:

\[
\boxed{
c^{C,TT}
=-v^2F
\left(e_1\otimes e_1-e_2\otimes e_2\right).
}
\]

Equivalently, in the original Cartesian basis,

\[
\boxed{
\frac{c^{C,TT}}{F}
=\begin{pmatrix}
-v^4&0&\nu v^3\\
0&v^2&0\\
\nu v^3&0&-\nu^2v^2
\end{pmatrix}.
}
\]

Status: `PROVED_HERE` by explicit TT projection.

It is traceless and transverse:

\[
\boxed{
\delta^{ij}c^{C,TT}_{ij}=0,
\qquad
p^ic^{C,TT}_{ij}=0.
}
\]

Status: `PROVED_HERE`.

For `k=\ell`, its TT amplitude is

\[
\boxed{-\frac12F,}
\]

so the chart-induced TT coefficient is not parametrically tiny.

---

## 9. Pure-gauge remainder

The full transported second-order tensor is

\[
\boxed{
c^{H}+\mathcal L_\eta t.}
\]

After subtracting the conformal scalar part and the TT part from Sections 6--8, the remaining tensor has zero TT projection and zero scalar-curvature projection.  For `p!=0` it is therefore a pure spatial gauge tensor

\[
\boxed{
\mathcal L_\zeta\delta.
}
\]

Status: `PROVED_HERE` by the nonzero-momentum scalar/vector/tensor decomposition of a symmetric tensor in three dimensions.

For the orthogonal Fourier witness one may choose a mixed-order gauge vector with amplitude

\[
\boxed{
\widetilde\zeta
=-\frac{iF}{K}
\left(
-\frac{\nu(1+v^2)}2,
0,
\frac{v(3-v^2)}2
\right),
}
\]

which reproduces the remaining pure-gauge tensor.

Status: `PROVED_HERE` by direct substitution into

\[
(\mathcal L_\zeta\delta)_{ij}
=i p_i\widetilde\zeta_j+i p_j\widetilde\zeta_i.
\]

Thus the complete second-order overlap relation is verified explicitly.

---

## 10. Atlas PASS

Combining the preceding sections,

\[
\boxed{
 c^H+\mathcal L_\eta t
 =c^{C,S}+c^{C,TT}+\mathcal L_\zeta\delta.
}
\]

Status: `PROVED_HERE` on the nonzero-mode orthogonal benchmark.

Therefore the two independently useful gauge representatives are related by exactly the second-order overlap law expected from one underlying metric geometry.

The Hamiltonian-constraint equation also transforms consistently:

\[
\boxed{
 R_{TH}^{(2)}+R^{(1)}[c^H]
 =R_{TC}^{(2)}+R^{(1)}[c^H+\mathcal L_\eta t]
 =0.
}
\]

Status: `PROVED_HERE`.

This is the first explicit two-chart atlas PASS in the project.

---

## 11. Consequences for Born--Janus bookkeeping

### 11.1 Raw common TT is not an invariant datum

In chart H,

\[
P_{TT}^{(p)}c^H=0,
\]

whereas in chart C,

\[
c^{C,TT}\neq0
\]

generically.

Thus

\[
\boxed{
\texttt{REFUTED: the numerical/raw value of a second-order common TT coefficient is gauge-atlas invariant.}
}
\]

This does **not** refute the existence of dynamically forced TT content.  It says that such content must be characterized by an atlas/gauge-invariant observable or equivalence class rather than by a raw TT coefficient in one spatial decomposition.

### 11.2 No new TT canonical pair is generated

The nonzero `c^{C,TT}` is determined algebraically by

\[
(t,s,\eta),
\]

with no independent homogeneous solution supplied.

Therefore it is a textbook example of the project distinction

\[
\boxed{
\text{TT composite/forced coefficient}
\neq
\text{new independent TT Cauchy datum}.
}
\]

Status: `PROVED_HERE` on this benchmark.

### 11.3 A one-chart TT residual is not a no-go

Any future second-order residual involving a TT projection must first be transported across the gauge atlas.  If it changes by the explicit `P_TT L_eta t` term, that change is chart geometry, not a physical obstruction.

Status: `PROVED_HERE` as a methodological consequence of the overlap calculation.

---

## 12. What this test does NOT prove

This calculation keeps the same normal/time gauge and changes only the spatial representative.

It therefore does not prove:

- existence of the parent scalar constraint;
- full normal-refoliation HDA closure;
- compatibility of two different time/CMC-type FP slices;
- vanishing of the strict second-order gravity--FP residual;
- global control of zero/boundary modes.

Statuses: `OPEN`.

The next atlas test must change the **normal gauge** as well, because that probes the scalar anchor rather than only spatial Diff covariance.

---

## Claim-status summary

- `PROVED_HERE`: spatial-harmonic and conformal scalar representatives are related by the explicit first-order spatial gauge vector `eta=-dE`.
- `PROVED_HERE`: `R^(1)[L_eta t]=-Psi Q(2k^2+k ell_z)/ell^2`.
- `PROVED_HERE`: the conformal-gauge bare mixed curvature is `R_TC^(2)=-2 Psi Q`.
- `PROVED_HERE`: the mixed Hamiltonian constraint transforms covariantly once the second-order gauge term `L_eta t` is included.
- `PROVED_HERE`: the conformal+TT chart acquires the fixed TT coefficient `P_TT^(p)(L_eta t)`.
- `PROVED_HERE`: for the orthogonal plus-polarized witness, `c_C^TT=-v^2 F(e1 e1-e2 e2)`.
- `PROVED_HERE`: the remaining difference is pure spatial gauge and an explicit `zeta` is given above.
- `PROVED_HERE`: the two spatial charts pass the second-order overlap relation without adding any independent TT datum.
- `REFUTED`: a raw second-order common TT coefficient is gauge-atlas invariant.
- `OPEN`: repeat the atlas test with a genuinely different normal/time FP gauge and compute the strict gravity--FP parent-scalar residual.
