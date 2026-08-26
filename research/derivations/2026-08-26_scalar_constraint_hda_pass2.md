# Scalar constraint / HDA pass 2 — 2026-08-26

## Goal

Refine the scalar-constraint problem after pass 1. Two questions are separated:

1. **Kinematic refoliation compatibility:** how do parent lapse/shift parameters map to the two physical metrics?
2. **Existence of a one-DOF parent reconstruction:** can the two physical metrics be obtained covariantly without introducing a second spin-2?

The main result of this pass is that (1) has a clean Lie-algebroid answer, while (2) is now the real obstruction. A second no-go excludes the simplest algebraic auxiliary-field repair.

---

## 1. Hypersurface-deformation algebroid morphism

Let the parent deformation parameter be

\[
u=(N,N^i),
\]

with associated spacetime vector along the hypersurface

\[
\xi(u)=Nn+N^ie_i.
\]

For branch \(\sigma=\pm\), decompose the **same** spacetime vector in the branch basis:

\[
\xi(u)=N_\sigma n_\sigma+N_\sigma^ie_i.
\]

This defines a state-dependent linear map on deformation parameters,

\[
\Phi_{\sigma,z}:u\mapsto u_\sigma=(N_\sigma,N_\sigma^i).
\]

For parent-normal deformations with zero parent shift,

\[
N_\sigma=\alpha_\sigma N,
\qquad
N_\sigma^i=b_\sigma^iN.
\]

Because \(\Phi_\sigma\) depends on the gravitational state, the correct bracket is the field-dependent (modified) bracket. If \(R_u\) denotes the parent anchor/action on phase space, then compatibility requires

\[
\boxed{
\Phi_\sigma([u,v]_P)
=
[\Phi_\sigma u,\Phi_\sigma v]_\sigma
+(R_u\Phi_\sigma)v
-(R_v\Phi_\sigma)u.
}
\]

This follows directly by computing the commutator of two deformations on a branch field in two ways:

\[
[R_u,R_v]g_\sigma=R_{[u,v]_P}g_\sigma,
\]

and

\[
[R^\sigma_{\Phi u},R^\sigma_{\Phi v}]
=R^\sigma_{[\Phi u,\Phi v]_\sigma+(R_u\Phi)v-(R_v\Phi)u}.
\]

Therefore the lapse/shift pullback is naturally a morphism of hypersurface-deformation **Lie algebroids**, not a fixed linear map of two Lie algebras.

Status: `PROVED_HERE` (with the standard HDA/algebroid structure as `KNOWN_THEOREM`).

### Interpretation of pass-1 mismatch

The frozen-coefficient test of pass 1 deliberately drops the two terms

\[
(R_u\Phi)v-(R_v\Phi)u.
\]

For nonconformal branch metrics these terms are therefore not optional corrections; they are precisely the terms that must repair the naive HDA mismatch.

---

## 2. Covariant-parent closure theorem

Suppose there exists a parent action

\[
S[\Phi,\psi_+,\psi_-]
\]

with exactly one spacetime Diff symmetry, and two physical metrics

\[
g_\sigma=\mathscr E_\sigma[\Phi]
\]

satisfying Diff equivariance

\[
\mathscr E_\sigma[f^*\Phi]=f^*\mathscr E_\sigma[\Phi].
\]

Then each matter action

\[
S_m^\sigma[g_\sigma,\psi_\sigma]
\]

is invariant under the **same** parent diffeomorphism. In a canonical decomposition, any purely second-class auxiliary sector can be eliminated with the Dirac bracket; the surviving Diff generators remain first-class and close under that Dirac bracket.

Thus, if a manifestly Diff-covariant one-graviton parent reconstruction can be constructed, the complicated field-dependent lapse/shift terms are not independent tunings: they are the canonical expression of the covariant parent symmetry.

Status: `KNOWN_THEOREM` (Dirac/Noether reduction), applied here to the Born–Janus architecture.

### Consequence

The central classical problem can be sharpened from

> invent reaction terms until `{H,H}` closes

into

> construct a Diff/Lorentz-covariant reconstruction with no additional gravitational Cauchy pair.

If that is achieved by a local parent action, HDA closure follows structurally (subject to regularity and boundary assumptions).

---

## 3. Algebraic auxiliary-field elimination no-go

Consider the apparently minimal repair of pass 1: add a covariant auxiliary tensor/coframe \(s\) with **no derivatives**, and suppose its vacuum equation is algebraic and uniquely solvable,

\[
E_s(g,s)=0
\quad\Longrightarrow\quad
s=S(g)
\]

near the vacuum.

Because the full equation is Diff covariant, the unique solution map is Diff natural:

\[
S[f^*g]=f^*S[g].
\]

If the equation contains no derivatives and there is no additional background tensor, then at a point the only zero-order natural symmetric rank-two tensor constructible from a Lorentz metric is

\[
S(g)=c\,g
\]

with constant \(c\) on a connected signature sector.

After eliminating the auxiliary field, any zero-order physical branch metric

\[
g_-=G_-(g,S(g))
\]

is itself a zero-order Diff-natural metric map, hence

\[
g_-=c' g.
\]

Vacuum normalization gives \(c'=1\), so

\[
\boxed{Dg_-|_0=+Dg|_0,}
\]

not the required Janus-odd tangent.

Therefore:

\[
\boxed{
\text{A uniquely eliminable, purely algebraic auxiliary tensor cannot generate }Dg_-=-Dg_+.
}
\]

Status: `PROVED_HERE` under the stated locality/uniqueness assumptions.

### Inverse-soldering check

For

\[
g_-=s^Tg^{-1}s,
\]

holding \(s\) fixed gives the attractive off-shell variation

\[
\delta g_-=-A^T\delta g A.
\]

But if an algebraic vacuum equation uniquely forces \(s=S(g)=g\), the **on-shell total derivative** includes \(DS/Dg=I\), and the minus sign disappears: \(g_-=g\).

This explains why an algebraic potential that simply pins the soldering to the dynamical metric cannot realize the Janus sign.

---

## 4. What kind of auxiliary sector can still work?

The previous no-go leaves only mechanisms in which the reconstruction is not a unique zero-order natural map of the parent metric:

1. **Differential constraint:** \(s\) is fixed by a covariant PDE plus boundary conditions, with no independent homogeneous data.
2. **Topological/degenerate auxiliary sector:** the auxiliary structure has gauge/topological freedom but no local propagating pair.
3. **Nonlocal/boundary reconstruction:** the partner metric is fixed from scattering/boundary data or a global deck structure.
4. **Additional propagating field:** logically possible but disfavored because it changes the DOF count unless further constraints remove it.

Current project preference: (1) or (2), with no second EH/Holst kinetic term.

Status: `PROVED_HERE` as an exhaustion of the assumptions of the algebraic no-go; viability of the surviving branches remains `CONJECTURE`.

---

## 5. Multiplier architecture that preserves independent matter

A covariant analogue of the successful reduced Dirac toy model is

\[
\boxed{
S=
S_{\rm Holst}[e,\omega]
+S_m^+[g_+(e,s),\psi_+]
+S_m^-[g_-(e,s),\psi_-]
+\int \Lambda\cdot\mathcal C[e,\omega,s].
}
\]

Here \(s\) has **no gravitational kinetic term** and \(\mathcal C=0\) is a Diff/Lorentz-covariant reconstruction constraint.

The two relevant variations are:

- \(\delta_\Lambda S=0\): fixes the allowed soldering/reconstruction independently of the matter equations;
- \(\delta_s S=0\): determines the multiplier \(\Lambda\) in response to the two matter stresses.

Thus the multiplier can absorb the matter reaction exactly as the Dirac multipliers did in the finite-dimensional/reduced calculation; it need not impose

\[
T_+=\mathcal JT_-.
\]

Status: `CONJECTURE` as a full theory architecture; the reaction mechanism is `PROVED_HERE` formally once the reconstruction constraints are second-class and regular.

### Necessary conditions on \(\mathcal C\)

A viable reconstruction constraint must satisfy:

1. **Gauge equivariance** under the single parent Diff/Lorentz action.
2. **No local homogeneous modes** in the auxiliary/common sector.
3. On physical Janus-odd tangent directions at the vacuum,

   \[
   Ds|_0=0
   \]

   modulo gauge, so that fixed-s inverse-soldering supplies the linear minus sign.
4. At second order it must reproduce the already established midpoint/common correction,

   \[
   s^{(2)}=k_2-\frac12H^2
   \]

   including the driven TT piece when present.

These are strong, falsifiable requirements.

---

## 6. Test of the most natural differential guess: mean-connection midpoint

A tempting covariant condition is to demand that the soldering/midpoint metric \(s\) have Levi-Civita connection equal to the arithmetic mean of the two branch connections,

\[
\boxed{
\Gamma[s]
\stackrel?=
\frac12(\Gamma[g_+]+\Gamma[g_-]).
}
\]

This is tensorially meaningful because the difference between the two sides is a tensor.

Take around flat space

\[
g_\pm
=\eta\pm\epsilon h
+\epsilon^2\left(s_2+\frac12h^2\right)+O(\epsilon^3),
\]

\[
s=\eta+\epsilon^2s_2+O(\epsilon^3).
\]

For a generic metric perturbation \(g=\eta+\epsilon h+\epsilon^2k\),

\[
\Gamma^{(1)\rho}{}_{\mu\nu}[h]
=\frac12\eta^{\rho\sigma}
(\partial_\mu h_{\sigma\nu}+\partial_\nu h_{\sigma\mu}-\partial_\sigma h_{\mu\nu}),
\]

and

\[
\Gamma^{(2)\rho}{}_{\mu\nu}[h,k]
=\Gamma^{(1)\rho}{}_{\mu\nu}[k]
-\frac12h^{\rho\sigma}
(\partial_\mu h_{\sigma\nu}+\partial_\nu h_{\sigma\mu}-\partial_\sigma h_{\mu\nu}).
\]

Averaging the \(+\) and \(-\) connections cancels the odd term but gives

\[
\frac12(\Gamma_++\Gamma_-)-\Gamma[s]
=
\epsilon^2\mathcal Q(h)+O(\epsilon^3),
\]

with

\[
\boxed{
\mathcal Q^\rho{}_{\mu\nu}(h)
=
\Gamma^{(1)\rho}{}_{\mu\nu}\!\left[\frac12h^2\right]
-\frac12h^{\rho\sigma}
(\partial_\mu h_{\sigma\nu}+\partial_\nu h_{\sigma\mu}-\partial_\sigma h_{\mu\nu}).
}
\]

Crucially, \(s_2\) cancels out. The condition does **not** solve for the common midpoint; instead it imposes a quadratic differential restriction on the relative graviton.

### Explicit TT counterexample

On a flat spatial patch choose

\[
h_{xx}=f(z),
\qquad
h_{yy}=-f(z),
\]

with all other components zero. Then

\[
(h^2)_{xx}=f^2,
\]

and because \(h^{z\sigma}=0\),

\[
\boxed{
\mathcal Q^z{}_{xx}=-\frac12f(z)f'(z),
}
\]

(up to the irrelevant signature convention for the raised \(z\) index).

For generic \(f\), this is nonzero. Therefore the mean-connection condition fails already at quadratic order for a perfectly simple TT shear.

Status: `REFUTED` as a generic midpoint/reconstruction constraint.

---

## 7. Structural consequence for the common TT sector

The failure above is consistent with the ADM result: the common second-order TT field is not generated by an algebraic or connection-midpoint identity. It is a **driven response** determined by the nonlinear evolution and boundary/initial conditions.

Therefore a successful `s`-constraint must be capable of encoding hyperbolic/elliptic reconstruction information while forbidding an independent homogeneous pair.

This is exactly the difficult middle ground:

\[
\text{differential enough to reconstruct the forced common sector}
\]

but

\[
\text{degenerate/constrained enough not to propagate a second graviton.}
\]

Status: `PROVED_HERE` as a necessary structural conclusion from the previous results.

---

## 8. Revised target for the next pass

Instead of guessing another algebraic midpoint, test a **differential second-class reconstruction constraint**.

The clean perturbative prototype is to split the Einstein equations in exponential variables,

\[
g_\pm=s e^{\pm X},
\]

into even and odd combinations:

\[
E_{\rm even}[s,X]
=\frac12\big(G[g_+]+G[g_-]\big),
\]

\[
E_{\rm odd}[s,X]
=\frac12\big(G[g_+]-G[g_-]\big).
\]

At weak field,

\[
E_{\rm odd}^{(1)}\sim G^{(1)}[h]
\]

carries the relative graviton, while

\[
E_{\rm even}^{(2)}
\sim
G^{(1)}[s_2]+G^{(2)}[h,h]
\]

has exactly the form of the forced common equation already found in ADM/Bondi.

The open issue is whether the even equation can be imposed as a **reconstruction condition with no homogeneous Cauchy pair**, rather than as a second Einstein kinetic sector.

Status: `CONJECTURE`.

### Immediate falsifier

If every local covariant implementation of the even reconstruction necessarily carries its own independent hyperbolic homogeneous data (or introduces the adjoint modes of a multiplier field), then a local Markovian one-phase-space completion is impossible. The project would then have to choose explicitly between:

- nonlocal/boundary reconstruction; or
- additional constrained/topological structure.

That is now the highest-value question.

---

## Primary external references used for the framework

- C. Teitelboim, *How commutators of constraints reflect the spacetime structure*, Ann. Phys. 79 (1973) 542–557, DOI 10.1016/0003-4916(73)90096-1.
- S. A. Hojman, K. Kuchař, C. Teitelboim, *Geometrodynamics Regained*, Ann. Phys. 96 (1976) 88–135, DOI 10.1016/0003-4916(76)90112-3.
- C. Blohmann, M. C. B. Fernandes, A. Weinstein, *Groupoid symmetry and constraints in general relativity*, Commun. Contemp. Math. 15 (2013) 1250061, arXiv:1003.2857.
- M. Montesinos, J. Romero, M. Celada, *Canonical analysis of Holst action without second-class constraints*, Phys. Rev. D 101 (2020) 084003, arXiv:1911.09690.
