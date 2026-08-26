# Scalar constraint / HDA pass 1 — 2026-08-26

## Goal

Test the current `ONE gravity + TWO induced metrics + TWO independent matters` architecture at the first genuinely dangerous point: the single Hamiltonian/scalar constraint before Diff reduction.

The calculation below is deliberately done first in ADM language because the Holst formulations reduce to the same hypersurface-deformation content after their own second-class sector is dealt with. The conclusions are then translated back to Cartan/Holst.

---

## 1. External standard input

For a spacetime-covariant canonical theory, the normal-normal bracket has the hypersurface-deformation form

\[
\{H[N],H[M]\}=D[q^{ij}(N\partial_jM-M\partial_jN)]
\]

(up to sign conventions and possible internal Gauss terms in connection variables).

Teitelboim derives this structure from path-independence/embeddability. Hojman–Kuchař–Teitelboim characterize GR from a representation of this deformation algebra under additional locality assumptions.

For a minimally coupled scalar on spatial metric \(\bar q_{ij}\),

\[
\mathcal H_\phi
=\frac12\left[
\frac{\pi^2}{\sqrt{\bar q}}
+\sqrt{\bar q}(\bar q^{ij}\partial_i\phi\partial_j\phi+m^2\phi^2)
\right],
\]

\[
D_\phi[v]=\int d^3x\,v^i\pi\partial_i\phi,
\]

and

\[
\{H_\phi[L],H_\phi[M]\}
=D_\phi[\bar q^{ij}(L\partial_jM-M\partial_jL)].
\]

Status: `KNOWN_THEOREM`.

---

## 2. Algebraic Cartan/Holst reconstruction no-go

Assume a second spacetime metric is to be reconstructed **algebraically, locally and without derivatives** from a single coframe and Lorentz connection,

\[
g^-_{\mu\nu}=F_{\mu\nu}(e,\omega),
\]

with no extra internal tensor field.

Under a local Lorentz transformation,

\[
e\mapsto \Lambda e,
\qquad
\omega_\mu\mapsto
\Lambda\omega_\mu\Lambda^{-1}
+\Lambda\partial_\mu\Lambda^{-1}.
\]

At one point choose \(\Lambda=I\) while \(\partial_\mu\Lambda\) is arbitrary. Then \(e\) is unchanged while \(\omega\) receives an arbitrary inhomogeneous shift. Local Lorentz invariance of an algebraic \(F\) therefore forces

\[
\frac{\partial F}{\partial\omega}=0.
\]

So \(F=F(e)\). With only \(\eta_{IJ}\), \(\epsilon_{IJKL}\) and an invertible coframe available, the only symmetric Lorentz-invariant rank-two spacetime tensor on a connected orientation sector is

\[
F_{\mu\nu}=c\,e^I{}_\mu e^J{}_\nu\eta_{IJ}=c\,g_{\mu\nu},
\]

where \(c\) is a constant (a discrete orientation sign does not produce a new Lorentzian metric). Vacuum normalization sets \(c=1\).

Therefore a single Holst pair \((e,\omega)\), with no derivatives and no additional tensor structure, cannot algebraically produce two distinct physical metrics.

In particular the discrete frame operation \(R=-I_4\) leaves \(g=e^T\eta e\) unchanged. It can encode orientation/PT data, but it is not by itself the metric conjugation.

Status: `PROVED_HERE`.

---

## 3. Shared-normal configuration-only HDA lemma

Take one parent ADM pair \((q_{ij},p^{ij})\), standard gravitational scalar constraint \(H_G\), and one independent scalar field coupled to an induced spatial metric

\[
\bar q_{ij}=\bar q_{ij}(q)
\]

with no momentum or spatial-derivative dependence.

Allow a field-dependent lapse rescaling

\[
\bar N=\alpha(q)N
\]

and, for this subsection, no normal tilt/shift admixture.

The total scalar constraint is

\[
H[N]=H_G[N]+H_\phi[\alpha N;\bar q].
\]

Because \(H_\phi\) has no \(p\)-dependence, the antisymmetrized gravity-matter cross bracket is zero: the only surviving non-derivative factors are proportional to \(NM-MN\).

Hence

\[
\{H[N],H[M]\}
=
D_G[q^{ij}\beta_j]
+D_\phi[\alpha^2\bar q^{ij}\beta_j],
\]

where

\[
\beta_j=N\partial_jM-M\partial_jN.
\]

If there is only one parent spatial Diff generator

\[
D_{\rm tot}[v]=D_G[v]+D_\phi[v],
\]

then closure for arbitrary independent scalar data requires

\[
\boxed{\alpha^2\bar q^{ij}=q^{ij}}.
\]

Equivalently,

\[
\boxed{\bar q_{ij}=\alpha^2 q_{ij}}.
\]

So the effective metric is conformal to the parent metric in this shared-normal, configuration-only class.

For two independent matter sectors the same condition applies separately to each sector.

Status: `PROVED_HERE` under the stated assumptions.

### Physical consequence

Conformally related Lorentz metrics have the same unparametrized null geodesics. Therefore this restricted architecture cannot realize the Janus requirement of distinct positive/negative gravitational lensing for the two photon sectors.

This does not refute the whole one-phase-space program. It refutes the simplest `same lapse + no tilt + configuration-only induced metric` implementation.

---

## 4. Momentum-dependent zero-tilt repair equation

Now allow

\[
\bar q_{ij}=\bar q_{ij}(q,p),
\qquad
\alpha=\alpha(q,p),
\]

still ultralocal in space and still with zero normal tilt.

Define

\[
K_{ij}
:=
\frac1M\frac{\delta H_\phi[\alpha M;\bar q]}{\delta p^{ij}},
\]

and

\[
\widehat K^{ij}
:=q^{ik}q^{jl}K_{kl}-q^{ij}q^{kl}K_{kl}.
\]

The only derivative-of-lapse term in the gravity-matter cross bracket comes from varying the \(-\sqrt q R\) part of \(H_G\). In canonical units it gives

\[
\mathcal X[N,M]
=-\int d^3x\sqrt q\,\beta_j\nabla_i\widehat K^{ij}.
\]

The scalar self-bracket is still

\[
D_\phi[\alpha^2\bar q^{ij}\beta_j].
\]

Therefore standard single-HDA closure requires the local identity

\[
\boxed{
\sqrt q\,\nabla_i\widehat K^{ij}
=
(\alpha^2\bar q^{ij}-q^{ij})\,\pi\partial_i\phi
}
\]

(up to the overall canonical normalization convention).

This is the **HDA repair equation** for a zero-tilt ultralocal phase-space reconstruction.

Status: `PROVED_HERE` under the stated ADM conventions.

### Homogeneous/principal-symbol corollary

Freeze the gravitational phase-space data and all reconstruction coefficients spatially. Choose a massless scalar configuration with constant \(\pi\) and constant spatial gradient \(\partial_i\phi\). Then \(K_{ij}\) and \(\widehat K^{ij}\) are constant, so

\[
\nabla_i\widehat K^{ij}=0.
\]

For arbitrary constant \(\pi\partial_i\phi\), closure again requires

\[
\alpha^2\bar q^{ij}=q^{ij}.
\]

Thus **ultralocal momentum dependence by itself does not repair a nonconformal HDA mismatch in the homogeneous/frozen-coefficient sector**.

A viable nonconformal construction must use at least one ingredient absent from this subcase: spatial derivatives, nonlocality/boundary data, state-dependent normal tilt whose gravitational brackets are essential, or auxiliary constrained fields.

Status: `PROVED_HERE` for the homogeneous/frozen-coefficient subcase.

---

## 5. The scalar constraint needs a lapse-shift pullback

The notation previously used in the project,

\[
H_m^\pm[g_\pm;N],
\]

hides an important geometric fact.

Let \(n^\mu\) be the unit normal chosen by the **parent** hypersurface deformation, and \(n_\pm^\mu\) the normals defined by the two physical metrics on the same hypersurface. Since each pair \((n_\pm,e_i)\) is a basis, write

\[
\boxed{
n^\mu=\alpha_\pm n_\pm^\mu+b_\pm^i e_i^\mu.
}
\]

Therefore a parent deformation \((N,N^i)\) is seen by sector \(\pm\) as

\[
N_\pm=\alpha_\pm N,
\qquad
N_\pm^i=N^i+b_\pm^iN.
\]

Hence the matter contribution to the **parent scalar constraint** is generically

\[
\boxed{
C_\pm[N]
=H_{\perp,\pm}[\alpha_\pm N]
+D_\pm[b_\pm^iN].
}
\]

The coefficients \(\alpha_\pm,b_\pm^i\) are state-dependent whenever the branch metrics are.

This means that checking two sector HDA algebras with the same lapse is not the correct nonlinear test. Their field-dependent lapse/shift pullback and its gravitational Poisson brackets are part of the scalar-constraint problem.

Status: `PROVED_HERE` kinematically.

### Frozen-coefficient warning

If \(\alpha,b^i\) are temporarily treated as fixed coefficients, then

\[
\{C[N],C[M]\}_{\rm matter}
=
H_\perp[\alpha b^j\beta_j]
+D[(\alpha^2\bar q^{ij}+b^ib^j)\beta_j].
\]

The unwanted normal term shows explicitly that the **field dependence** of \(\alpha,b\) and its brackets with the gravitational variables are essential. A frozen two-metric algebra is not enough.

Status: `PROVED_HERE`.

---

## 6. Linear exponential variables relative to a parent midpoint

Take a parent midpoint metric \(g_0\) and

\[
g_\pm=g_0e^{\pm X},
\]

with \(X\) self-adjoint relative to \(g_0\). At a point in a parent orthonormal ADM frame,

\[
g_0=\mathrm{diag}(-1,\delta_{ij}),
\]

self-adjointness gives the block form

\[
X=
\begin{pmatrix}
a&b_j\\
-b^i&S^i{}_j
\end{pmatrix},
\qquad S_{ij}=S_{ji}.
\]

To first order,

\[
\delta N_\pm=\pm\frac a2,
\qquad
N_\pm^i=\mp b^i,
\qquad
q^\pm_{ij}=\delta_{ij}\pm S_{ij}.
\]

Thus

\[
\alpha_\pm^2(q_\pm)^{ij}
=
\delta^{ij}\pm(a\delta^{ij}-S^{ij})+O(X^2).
\]

The lapse scalar \(a\) can only change the trace part. A relative spatial shear/TT component \(S^{TF}_{ij}\) is therefore exactly the part that the shared-normal configuration-only HDA lemma cannot accommodate.

This identifies what the nonlinear canonical reconstruction must do: the mixed block \(b_i\), momentum/connection dependence, derivative/nonlocal terms or auxiliary constraints must participate in refoliation closure whenever a nonconformal relative spin-2 shear is present.

Status: `PROVED_HERE`.

---

## 7. Consequence for the Cartan/Holst route

The old target

\[
g_\pm[e,\omega]\quad\text{local algebraic}
\]

is too strong and, without extra structure, impossible.

The remaining minimal routes are:

1. **derivative/connection reconstruction** using tensorial combinations such as extrinsic curvature, torsion or curvature; then closure and extra-DOF risks must be tested;
2. **nonlocal/constraint reconstruction** (York/elliptic/boundary/deck data); locality of the reduced map is abandoned but the parent may still be local;
3. **auxiliary soldering/coframe variables with no second gravitational kinetic term**, removed by second-class constraints; this preserves the one-graviton count if the full constraint algebra closes;
4. a genuine additional dynamical field — least preferred because it changes the DOF count unless further constraints exist.

The current project preference is (3), possibly with (1)/(2) emerging after reduction.

---

## 8. Revised central problem

The parent scalar generator should no longer be written schematically with the same sector lapse. For parent shift zero, the correct target is of the form

\[
\boxed{
H_{BJ}[N]
=H_G[N]
+\sum_{\sigma=\pm}
\left(
H_{\perp,\sigma}[\alpha_\sigma N]
+D_\sigma[b_\sigma^iN]
\right)
+\text{constraint-reaction terms}.
}
\]

The coefficients and reaction terms are determined by the conjugation/soldering constraints.

The true closure question is whether the pullback from parent deformations to the two branch decompositions defines a morphism of the corresponding hypersurface-deformation **algebroids** after the Janus second-class sector is reduced.

This is stricter and more precise than merely asking whether two separate `H-H` brackets look similar.

Status of existence: `CONJECTURE`.

---

## 9. Immediate falsifier for the next pass

Construct the constrained auxiliary-coframe parent and calculate the principal part of

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D.
\]

If, after including the field-dependent lapse/shift pullback and Dirac reaction terms, an independent coefficient remains multiplying either

\[
D_+[v_+]-D_-[v_-],
\]

or an independent normal matter constraint, then the single-HDA architecture fails.

If all such terms combine into one diagonal Diff/Gauss generator, the classical constraint obstruction is passed.
