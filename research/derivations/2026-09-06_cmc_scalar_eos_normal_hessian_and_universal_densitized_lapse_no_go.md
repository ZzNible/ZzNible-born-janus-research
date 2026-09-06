# CMC scalar EOS-dressed normal response, second-jet Hessian, and universal densitized-lapse no-go

**Date:** 2026-09-06

## Purpose

The previous pass established a restricted linear Layer-II PASS for the constrained scalar sector on a flat time-symmetric CMC/spatial-harmonic patch.  In particular, all scalar gravitational variables were elliptically reconstructed from matter, and a state-dependent relative normal scale `a[z,psi]` together with the full FP tilt repaired the normal-normal HDA structure function on the gauge slice.

This pass asks what survives when the equation of state is varied and when one starts probing the nonlinear scalar jet.

The main conclusions are:

1. the CMC normal response depends on `rho+S`, not only on the Hamiltonian-constraint source `rho`; therefore two matter configurations with identical instantaneous gravitational canonical data can require different relative-normal scales;
2. a universal gravity-only `a(q,p)` is excluded on this source-rich CMC benchmark if one insists on the fully odd scalar spacetime tangent;
3. the previously attractive signed densitized lapse `N/sqrt(q)` is not universal in the constrained scalar sector; no single constant density weight makes the sheet lapse descriptor odd for both dust and radiation;
4. under analytic sheet exchange, the relative-normal second jet is already fixed kinematically by the first lapse perturbation: `A_2=-2 alpha^2`;
5. the actual second scalar metric/readout jet is determined by the Hessian of the full nonlinear constraint/gauge system through an implicit-function formula.  It is not fixed by the linear CMC pass and is generically source- and Green-operator dependent;
6. an explicit one-mode curvature calculation shows how a restricted local `mu h^2` ansatz acquires a source-dependent projected coefficient and a separate zero-mode condition.  This confirms that the old Layer-I parameter `mu>3/2` cannot simply be transplanted as a universal CMC spatial coefficient.

No nonlinear scalar stability PASS is claimed here.

---

## 1. Linear CMC equations for a barotropic perfect fluid

Keep the flat, time-symmetric, nonzero-mode CMC/spatial-harmonic benchmark of the previous pass.

The linear Hamiltonian constraint is

\[
\boxed{
\Delta\psi=-4\pi G\,\delta\rho_D,
}
\]

where `delta rho_D` is the one-parent active/difference density source.

Status: `PROVED_HERE` in the previous pass.

The standard CMC lapse-preservation equation at the same background is

\[
\boxed{
\Delta\alpha=4\pi G\,(\delta\rho_D+\delta S_D),
}
\]

with

\[
S:=q^{ij}T_{ij}.
\]

Status: `KNOWN_THEOREM` / standard ADM CMC gauge preservation in the declared sign convention.

For a barotropic perfect fluid

\[
p=w\rho,
\qquad
S=3p=3w\rho,
\]

so

\[
\boxed{
\Delta\alpha
=4\pi G(1+3w)\delta\rho_D.
}
\]

Using the same inverse-Laplacian/boundary prescription in the two linear equations gives

\[
\boxed{
\alpha=-(1+3w)\psi.
}
\]

Status: `PROVED_HERE` on the stated CMC patch.

Special cases are

\[
\boxed{\alpha_{dust}=-\psi,}
\]

and

\[
\boxed{\alpha_{rad}=-2\psi.}
\]

---

## 2. Relative-normal response for a fully odd scalar spacetime tangent

Write the signed plus lapse and relative normal coefficient as

\[
N_+=1+\epsilon\alpha+O(\epsilon^2),
\]

\[
\boxed{
a=-1+\epsilon A_1+O(\epsilon^2).}
\]

The same-spacetime-vector descriptor relation gives

\[
N_-=a^{-1}N_+.
\]

Writing

\[
N_-=-1+\epsilon\alpha_-+O(\epsilon^2),
\]

one obtains

\[
\boxed{
\alpha_-=-\alpha-A_1.
}
\]

Status: `PROVED_HERE`.

On an instantaneous zero-shift slice,

\[
g_{00}=-N^2.
\]

Demand the scalar spacetime metric tangent be odd:

\[
\delta g^-_{00}=-\delta g^+_{00}.
\]

This is equivalent to

\[
\alpha_-=\alpha,
\]

hence

\[
\boxed{
A_1=-2\alpha.
}
\]

Status: `PROVED_HERE` under the declared odd-full-scalar-tangent target.

For a barotropic fluid,

\[
\boxed{
A_1=2(1+3w)\psi.
}
\]

Therefore

\[
\boxed{A_1^{dust}=2\psi,}
\]

while

\[
\boxed{A_1^{rad}=4\psi.}
\]

---

## 3. Source-rich no-go for a gravity-only scalar normal scale

Consider two source configurations on the same time-symmetric CMC slice:

- configuration D: a dust perturbation with density difference `delta rho_D=R`;
- configuration R: a radiation perturbation with the **same** density difference `delta rho_D=R`;
- choose both to have vanishing scalar momentum source on the slice.

The Hamiltonian constraint is identical in the two cases:

\[
\Delta\psi=-4\pi G R.
\]

Thus, with the same boundary prescription, the instantaneous spatial metric perturbation `q` is the same.  The gravitational momentum is also the same on the time-symmetric witness.

But CMC preservation gives

\[
\alpha_D=-\psi,
\qquad
\alpha_R=-2\psi,
\]

and therefore the odd-spacetime-metric condition requires

\[
A_{1,D}=2\psi,
\qquad
A_{1,R}=4\psi.
\]

Hence the same instantaneous gravitational canonical state `(q,p)` requires two different relative-normal responses.

Therefore:

\[
\boxed{
\texttt{REFUTED: a universal gravity-only }a=a(q,p)
\texttt{ can realize the fully odd CMC scalar spacetime tangent for arbitrary source-rich EOS data.}
}
\]

Status: `REFUTED` under the stated CMC/odd-tangent/source-rich assumptions.

This is a concrete perfect-fluid realization of the more general obstruction to a universal gravity-only normal clock in the presence of arbitrary matter stress.

The minimal surviving possibility is that `a` is reconstructed from the **full coupled** constraint/gauge system, equivalently from a matter-dressed FP normal connection, while remaining vertical enough not to modify own-sheet matter equations.

Status of that completion: `CONJECTURE`.

---

## 4. Dust+radiation mixture

For independent dust and radiation perturbations define

\[
\delta\rho_D
=\delta\rho_D^{d}+\delta\rho_D^{r}.
\]

Then

\[
\boxed{
\Delta\psi
=-4\pi G
(\delta\rho_D^{d}+\delta\rho_D^{r}),
}
\]

whereas CMC preservation gives

\[
\boxed{
\Delta\alpha
=4\pi G
(\delta\rho_D^{d}+2\delta\rho_D^{r}).
}
\]

Status: `PROVED_HERE`.

Thus the spatial Hamiltonian constraint sees the total active density, while the normal gauge response resolves the EOS-weighted combination `rho+S`.

The relative-normal first jet is

\[
\boxed{
A_1=-2\alpha
=-8\pi G\,\Delta^{-1}
(\delta\rho_D^{d}+2\delta\rho_D^{r})
}
\]

with the sign of `Delta^{-1}` understood in the declared convention.

Status: `PROVED_HERE`.

This makes explicit that the scalar normal soldering is a source-dressed elliptic functional, not a pointwise function of the spatial metric alone.

---

## 5. Analytic sheet exchange fixes the second relative-normal jet

Now expand to second order:

\[
N_+
=1+\epsilon\alpha+\epsilon^2u+O(\epsilon^3).
\]

Assume the two metric readouts have odd first and common-even second `g_{00}` coefficients, as required by an analytic sheet exchange around the symmetric point:

\[
g_{00,+}
=-1+\epsilon h_{00}+\epsilon^2c_{00}+O(\epsilon^3),
\]

\[
g_{00,-}
=-1-\epsilon h_{00}+\epsilon^2c_{00}+O(\epsilon^3).
\]

Since `g_00=-N^2`, the signed minus lapse is then

\[
\boxed{
N_-
=-1+\epsilon\alpha-\epsilon^2u+O(\epsilon^3).
}
\]

Status: `PROVED_HERE`.

Write

\[
\boxed{
a
=-1+\epsilon A_1+\epsilon^2A_2+O(\epsilon^3).}
\]

Expanding

\[
N_-=a^{-1}N_+
\]

gives

\[
a^{-1}
=-1-\epsilon A_1
-\epsilon^2(A_2+A_1^2)+O(\epsilon^3).
\]

Matching coefficients yields

\[
\boxed{A_1=-2\alpha}
\]

and

\[
\boxed{A_2=-2\alpha^2.}
\]

Status: `PROVED_HERE`.

The second result is independent of the unknown plus-sheet second-order lapse coefficient `u`.

For a single barotropic fluid,

\[
\boxed{
A_2
=-2(1+3w)^2\psi^2.
}
\]

Thus

\[
\boxed{A_2^{dust}=-2\psi^2,}
\]

\[
\boxed{A_2^{rad}=-8\psi^2.}
\]

This is a kinematic sheet-parity result, not yet the second-order CMC lapse equation.

---

## 6. No universal constant density weight for the scalar lapse descriptor

A previous bare-DeWitt pass found the attractive exact identity

\[
\frac{N_-}{\sqrt{q_-}}
=-\frac{N_+}{\sqrt{q_+}}
\]

for the two pointwise DeWitt inversion branches.

That identity must now be tested rather than promoted to the constrained scalar sector.

On the present spatial-harmonic scalar tangent,

\[
\operatorname{tr}h=8\psi,
\]

so for an odd spatial tangent

\[
\sqrt{q_+}=1+4\epsilon\psi+O(\epsilon^2),
\]

\[
\sqrt{q_-}=1-4\epsilon\psi+O(\epsilon^2).
\]

Define a general density-weighted lapse

\[
\boxed{
\mathcal N_s
:=\frac{N}{(\sqrt q)^s}.
}
\]

Using

\[
\frac{N_-}{N_+}=a^{-1}
=-1-2(1+3w)\epsilon\psi+O(\epsilon^2)
\]

and

\[
\left(\frac{\sqrt{q_+}}{\sqrt{q_-}}\right)^s
=1+8s\epsilon\psi+O(\epsilon^2),
\]

one obtains

\[
\boxed{
\frac{\mathcal N_{s,-}}{\mathcal N_{s,+}}
=-1-
\left[2(1+3w)+8s\right]
\epsilon\psi
+O(\epsilon^2).
}
\]

Status: `PROVED_HERE`.

For exact oddness at first order, the weight would have to be

\[
\boxed{
s=-\frac{1+3w}{4}.}
\]

Thus

\[
\boxed{s_{dust}=-\frac14,}
\qquad
\boxed{s_{rad}=-\frac12.}
\]

No single constant density weight works for both source types.

Therefore:

\[
\boxed{
\texttt{REFUTED: there exists one universal EOS-independent constant-weight densitized lapse that is the odd scalar sheet descriptor on this CMC source-rich family.}
}
\]

Status: `REFUTED` under the declared CMC/odd-tangent assumptions.

In particular the earlier candidate `s=1`, i.e. `N/sqrt(q)`, remains an exact identity for the bare pointwise DeWitt branches but is **not** a universal constrained-scalar law.

---

## 7. The nonlinear scalar second jet is an implicit-function problem

Let the gauge-fixed scalar gravitational auxiliaries/readout variables be collectively

\[
Y,
\]

and let the independent matter data be collectively

\[
m.
\]

Write the full nonlinear Hamiltonian, momentum, CMC and spatial-harmonic equations schematically as

\[
\boxed{
F(Y,m)=0.
}
\]

Assume the linearized operator

\[
\boxed{
\mathcal A:=D_YF
}
\]

is invertible on the declared nonzero-mode/boundary patch.

Then the Banach-space implicit-function theorem yields a local reconstruction

\[
Y=Y(m).
\]

Status: `KNOWN_THEOREM` plus local application under the invertibility hypothesis.

For a matter tangent `u`,

\[
\boxed{
Y_u
:=DY[u]
=-\mathcal A^{-1}F_m[u].
}
\]

Differentiating once more in directions `u,v` gives

\[
\boxed{
\begin{aligned}
D^2Y[u,v]
=-\mathcal A^{-1}\Big(&
F_{YY}[Y_u,Y_v]
+F_{Ym}[Y_u,v]\\
&+F_{mY}[u,Y_v]
+F_{mm}[u,v]
\Big).
\end{aligned}
}
\]

Status: `PROVED_HERE` from the standard implicit-function Hessian formula.

Because `A^{-1}` contains the elliptic inverses of the CMC/spatial-harmonic blocks, the reconstructed second jet is generically pseudodifferential on the slice and acts bilinearly on the **full coupled matter tangent**, not merely on one local scalar metric amplitude.

Status: `PROVED_HERE` for the presence of `A^{-1}`; generic nonlocal/source dependence is the direct structural consequence on patches where the displayed source terms are nonzero.

---

## 8. Scope correction to the old scalar `mu`

The earlier Layer-I reduced radiation/dust analysis used the explicit four-dimensional metric-component family

\[
\boxed{
g_\pm
=\bar g\pm h
+\mu h\bar g^{-1}h
+O(h^3),
}
\]

and found the healthy region

\[
\boxed{\mu>\frac32}
\]

on its declared cosmological reduced gauge/variable choice.

Status: prior `PROVED_HERE` / reduced `PASS`.

The present CMC/spatial-harmonic scalar tangent is a different gauge/parameterization.  In particular, the old radiation benchmark used a linear scalar tangent with temporal/shift components and vanishing spatial `h_ij`, whereas the present benchmark explicitly uses a nonzero spatial scalar `h_ij`.

Therefore a coefficient extracted from the present spatial second jet is **not automatically the same invariant quantity** as the old Layer-I `mu`.

Hence:

\[
\boxed{
\texttt{REFUTED: the linear CMC reconstruction by itself predicts a unique scalar }\mu_{eff}
\texttt{ that can be inserted directly into the old }\mu>3/2\texttt{ criterion.}
}
\]

Status: `REFUTED`.

To compare the two analyses, one must reconstruct the complete second-order four-metric in one common gauge or use gauge-invariant reduced observables.

---

## 9. Explicit single-mode second-order curvature witness

Although no universal `mu` exists, a restricted one-mode calculation is useful as a falsification benchmark.

Take one spatial Fourier mode

\[
\boxed{
\psi=P\cos(kx).
}
\]

Spatial harmonic gauge gives

\[
\Delta E=\psi,
\qquad
E=-\frac{P}{k^2}\cos(kx).
\]

Therefore

\[
h_{ij}
=2\psi\delta_{ij}+2\partial_i\partial_jE
=\operatorname{diag}(4\psi,2\psi,2\psi).
\]

Status: `PROVED_HERE`.

Restrict, only for this witness, to the bare local second-order spatial ansatz

\[
\boxed{
q_{ij}
=\delta_{ij}
+\epsilon h_{ij}
+\epsilon^2\mu(h^2)_{ij}.
}
\]

Thus

\[
q_{xx}
=1+4\epsilon\psi+16\mu\epsilon^2\psi^2,
\]

\[
q_{yy}=q_{zz}
=1+2\epsilon\psi+4\mu\epsilon^2\psi^2.
\]

For a diagonal metric

\[
ds^2=A(x)dx^2+B(x)(dy^2+dz^2),
\]

a direct Christoffel contraction gives

\[
\boxed{
R
=-\frac{
4AB B''-A(B')^2-2BA'B'
}{2A^2B^2}.
}
\]

Status: `PROVED_HERE` by direct computation.

Substituting the above `A,B` and expanding to `O(epsilon^2)` gives

\[
\boxed{
R[q]
=4\epsilon Pk^2\cos(kx)
+\epsilon^2P^2k^2
\left[
-7+(16\mu-17)\cos(2kx)
\right]
+O(\epsilon^3).
}
\]

Status: `PROVED_HERE`.

The linear term agrees with

\[
R^{(1)}=-4\Delta\psi.
\]

---

## 10. Second-order Hamiltonian projection in the restricted ansatz

Take the time-symmetric sub-witness with vanishing first-order extrinsic curvature contribution and write the second-order active density as

\[
\boxed{
\rho_D^{(2)}
=\rho_0^{(2)}
+\rho_2^{(2)}\cos(2kx).
}
\]

Then the Hamiltonian constraint

\[
R=16\pi G\rho_D
\]

gives separately:

### Zero mode

\[
\boxed{
-7P^2k^2
=16\pi G\rho_0^{(2)}.
}
\]

The single parameter `mu` cannot tune this mode.

Status: `PROVED_HERE` within the restricted ansatz.

If the physical second-order source does not satisfy this relation, an additional background/corner/common scalar component is required.  This is consistent with the project's repeated separation of nonzero-mode reconstruction from zero-mode/global backreaction.

### Double-frequency mode

\[
\boxed{
(16\mu-17)P^2k^2
=16\pi G\rho_2^{(2)}.
}
\]

Hence the projected coefficient is

\[
\boxed{
\mu_{proj}
=\frac{17}{16}
+\frac{\pi G\rho_2^{(2)}}{P^2k^2}.
}
\]

Status: `PROVED_HERE` within the restricted ansatz.

For the artificial source choice

\[
\rho_2^{(2)}=0,
\]

one gets

\[
\boxed{\mu_{proj}=\frac{17}{16}.}
\]

This number must **not** be compared directly to the earlier cosmological criterion `mu>3/2` as if the two `mu`'s were the same invariant coefficient.  The gauges, linear tangents and second-order ansätze differ.

The actual lesson is instead:

\[
\boxed{
\text{the constrained second jet resolves source harmonics and zero modes separately and is not captured generically by one universal local scalar coefficient.}
}
\]

Status: `PROVED_HERE` for this witness; the general statement follows from the implicit-function structure above.

---

## 11. Consequence for the full FP normal connection

The mixed-EOS witness proves that the scalar normal response cannot be determined from the instantaneous gravitational canonical variables alone on the present CMC slice.

This is precisely the situation for which the full coupled FP operator was introduced:

\[
\mathcal M^\alpha{}_A
=\{\chi^\alpha,C_A^{grav}+C_A^{matter}\}.
\]

Even when the gauge functions `chi` are matter-independent, `M` is matter-dressed through the full constraints.

The exact gauge coordinate

\[
Y^A=(\mathcal M^{-1})^A{}_{\alpha}\chi^\alpha
\]

still satisfies on the gauge slice

\[
\{Y^A,C[\epsilon]\}=\epsilon^A,
\]

while its direct matter derivative vanishes there because `chi=0`.

Status: previous `PROVED_HERE`.

Therefore matter-dressing of the normal/descriptor connection is not an arbitrary new force term; it is the expected gauge-preservation response of the coupled constraint system.

Whether the resulting complete scalar generator remains first-class is still `CONJECTURE` and must be tested with the horizontal defect `R_H`.

---

## 12. Revised nonlinear scalar target

The next scalar calculation should no longer ask:

\[
\text{“what constant }\mu\text{ do the constraints choose?”}
\]

The correct question is:

\[
\boxed{
\text{what bilinear second-jet operator }D^2Y
\text{ is generated by the full coupled constraint/gauge system?}
}
\]

This operator must then be inserted into the complete four-metric readouts and tested for:

- scalar reduced kinetic/gradient stability;
- correct source-rich sheet sign including descriptor reaction;
- absence of a new scalar gravitational canonical pair;
- horizontal HDA closure `R_H=0`;
- compatibility with the hard TT DeWitt/anti-cotangent branch on mixed TT-scalar directions.

Status: `CONJECTURE` as the surviving nonlinear completion program.

---

## 13. New falsifiers

Three sharp falsifiers now emerge.

### F1 — coupled implicit reconstruction

If the nonlinear CMC/spatial-harmonic operator `D_YF` loses invertibility on a regular source-rich patch, the local constrained-scalar reconstruction bifurcates or develops an extra mode.

Status: `CONJECTURE` as test criterion.

### F2 — scalar stability after actual reconstruction

If the complete reconstructed second jet produces a negative kinetic or gradient direction in the reduced matter+gravity scalar system for a regular dust/radiation patch, the present constrained-scalar rescue fails.

Status: `CONJECTURE` as test criterion.

### F3 — horizontal HDA defect

Even if the scalar reduced action is healthy, a nonzero

\[
\boxed{R_H}
\]

at the first nonlinear source-rich order would refute the current one-parent scalar generator.

Status: previous `PROVED_HERE` for `R_H` as the appropriate horizontal closure diagnostic; nonlinear value remains `OPEN`.

---

## Claim-status summary

- `PROVED_HERE`: for a barotropic perfect fluid on the linear flat CMC patch, `alpha=-(1+3w)psi`.
- `PROVED_HERE`: the odd scalar spacetime tangent requires `A_1=-2 alpha=2(1+3w)psi`.
- `REFUTED`: one universal gravity-only relative-normal scale `a(q,p)` can realize that odd scalar tangent for source-rich dust and radiation states with identical instantaneous gravitational canonical data.
- `PROVED_HERE`: for a dust+radiation mixture, the Hamiltonian constraint sees `delta rho_d+delta rho_r` while CMC normal response sees `delta rho_d+2 delta rho_r`.
- `PROVED_HERE`: analytic odd-first/common-even sheet exchange of `g_00` plus `N_-=a^{-1}N_+` fixes `A_2=-2 alpha^2` independently of the unknown second-order plus lapse coefficient.
- `REFUTED`: a universal EOS-independent constant-weight densitized lapse is the odd scalar sheet descriptor on the source-rich CMC family; the required weight is `s=-(1+3w)/4`.
- `PROVED_HERE`: the second constrained scalar jet obeys the displayed implicit-function Hessian formula.
- `REFUTED`: the linear CMC pass alone fixes a unique scalar `mu_eff` directly comparable to the earlier Layer-I `mu>3/2` coefficient.
- `PROVED_HERE`: for the explicit one-mode restricted ansatz, `R=4 epsilon P k^2 cos(kx)+epsilon^2 P^2 k^2[-7+(16mu-17)cos(2kx)]+O(epsilon^3)`.
- `PROVED_HERE`: in that restricted time-symmetric ansatz, the zero and `2k` Hamiltonian projections are independent and `mu_proj=17/16+pi G rho_2^(2)/(P^2k^2)`.
- `CONJECTURE`: the full coupled FP/constraint reconstruction yields a healthy bilinear scalar second jet with no additional gravitational pair and vanishing horizontal HDA defect.
