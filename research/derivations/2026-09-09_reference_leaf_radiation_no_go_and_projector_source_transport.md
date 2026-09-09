# Strict reference-leaf radiation no-go and the unique dust/radiation projector source transport

**Date:** 2026-09-09

## Executive result

This pass corrects the immediate research route and sharpens the radiation obstruction.

A repository audit shows that the apparently natural next step proposed in the preceding pass -- adding one auxiliary Cartan/Holst soldering variable -- had already been tested and closed on 2026-09-03.  The minimal regular one-pair soldering extension is therefore **not** reopened here.

The new results are:

1. The concrete strict reference-leaf scalar candidate

\[
C_*[u]=C_G[u]+C_+^m[u;g_+]+\widehat C_-^m[\Phi_*(u);g_-]
\]

is **exactly incompatible** with the source-audited Janus radiation Friedmann source on a generic two-population FLRW branch if it is interpreted as direct own-sheet matter Hamiltonian substitution with the same-vector common-time descriptor.

2. This is nonperturbative.  For radiation the strict scalar gives

\[
Q_+/a-Q_-/b,
\]

whereas Janus requires

\[
(Q_+-Q_-)/a.
\]

Thus `C_*` itself, not merely an arbitrary algebraic subclass, is refuted as the exact source completion unless an additional variational/Legendre source term is supplied.

3. Nevertheless the desired dust+radiation source transport has a remarkably simple and unique **linear** form on the two-dimensional isotropic stress space.  Writing

\[
S:=3p,
\qquad
\Omega:=b/a,
\]

and `v=(rho,S)^T`, the unique linear map that fixes dust and scales radiation by `Omega` is

\[
\boxed{
\mathsf M_\Omega
=\begin{pmatrix}
1 & \Omega-1\\
0 & \Omega
\end{pmatrix}.
}
\]

It obeys

\[
\mathsf M_{\Omega_2}\mathsf M_{\Omega_1}
=\mathsf M_{\Omega_2\Omega_1},
\qquad
\mathsf M_{\Omega}^{-1}=\mathsf M_{\Omega^{-1}},
\]

so sheet exchange `Omega -> Omega^{-1}` is exact inverse transport.

4. Equivalently, if `P_R` projects an isotropic stress onto its radiation-like traceless component,

\[
\boxed{
\mathsf M_\Omega
=I+(\Omega-1)P_R
=e^{(\ln\Omega)P_R}.
}
\]

This is an unexpectedly clean source-space representation of the scale-ratio group.

5. At first order,

\[
\mathsf M_\Omega
=I-2\varepsilon r P_R+O(\varepsilon^2),
\]

so the missing density correction is exactly

\[
\boxed{\delta\rho_X=-2\varepsilon r\,S.}
\]

It vanishes for dust and gives the required `-2 epsilon r rho` for radiation.

6. The previously derived constant-`w` formula `Upsilon_w=Omega^(3w)` remains correct **inside an EOS-preserving scalar-multiple ansatz**, but it cannot be the action of one universal linear chain-rule operator on every constant-`w` perfect-fluid line when `Omega != 1`.  A linear operator in two dimensions cannot have a continuum of distinct EOS eigenvectors with distinct eigenvalues.

The surviving task is therefore not to invent another auxiliary field.  It is to determine whether a genuine nonlocal/normal-redressed **variational** gravitational reconstruction can realize the projector transport `M_Omega` as a chain-rule/Legendre source map while preserving one parent scalar constraint and own-sheet minimal matter.

---

## 1. Repository correction: do not reopen the one-pair Cartan/Holst auxiliary

The repository already contains:

`research/derivations/2026-09-03_*minimal_Cartan_Holst_soldering_pair*`

(commit `51963eec4127427e1d91a21f91a5da4228fcf20a`).

Its established results include:

- a holonomic pair `pi_s≈0`, `s-S[z]≈0` is symplectically inert after Dirac reduction;
- a regular graph-type active pair changes the symplectic form only by the skew two-form `delta A wedge delta S` and cannot cancel the previously isolated symmetric mixed source kernel;
- an ordinary algebraic auxiliary whose secondary is `partial_s C=0` is forced out of a matter-independent physical metric once two independent EOS sectors (dust and radiation suffice) are admitted;
- allowing the eliminated auxiliary to depend on matter abandons the strict matter-independent readout architecture and generically creates Schur-complement matter interactions.

Status: previous `PROVED_HERE` / `REFUTED` results, now re-audited before continuing.

Therefore the proposal in the immediately preceding pass to test a new single auxiliary `s` would duplicate a branch already closed.

Status:

\[
\boxed{\texttt{REFUTED: reopen a generic one-pair regular Cartan/Holst soldering auxiliary as the next minimal escape.}}
\]

This does not refute reconstructed soldering `s=s[z]` as a kinematic identity; it refutes the extra regular one-pair auxiliary repair under the previously stated assumptions.

---

## 2. The concrete strict reference-leaf scalar candidate

The fixed reference-leaf construction defined the candidate

\[
\boxed{
C_*[u]
=C_G[u]
+C_+^m[u;g_+]
+\widehat C_-^m[\Phi_*(u);g_-].
}
\]

Status: prior `CONJECTURE` as a nonlinear Born--Janus scalar candidate.

Here:

- one gravitational phase space is used;
- the minus metric is the reduced-deck slice readout extended equivariantly along a fixed reference gauge leaf;
- `Phi_*` is determined by decomposing the same parent spacetime gauge vector with respect to the two induced metrics/embeddings;
- there is no direct cross-matter density and no extra gravitational canonical pair.

Status: prior construction.

The fixed reference-leaf HDA tests remain important: local nonzero-mode second-order closure and the tested mixed zero/nonzero-mode obstruction passed in the stated class.

Status: prior `PROVED_HERE`.

The present test is different: **source matching to the published radiation FLRW equations**.

---

## 3. Same-vector descriptor in the source common-time FLRW gauge

The 2021 Janus FLRW source uses one common chronological marker and writes both displayed metrics with unit temporal coefficient,

\[
ds_+^2=-(dx^0)^2+a^2d\Sigma^2,
\qquad
 ds_-^2=-(dx^0)^2+b^2d\Sigma^2.
\]

Status: `SOURCE_JANUS`.

For the same homogeneous spacetime vector and zero relative tilt, the magnitude of the ADM lapse descriptor is therefore the same on the two displayed sheets,

\[
\boxed{N_-=N_+}
\]

with the antichronous orientation sign treated separately by the hatted minus block.

Status: `PROVED_HERE` from same-vector decomposition in this source gauge.

Thus on the homogeneous physical slice,

\[
\boxed{\Phi_*(N,0)=(N,0)}
\]

in lapse magnitude.

Status: `PROVED_HERE` under the source-gauge benchmark.

This is precisely why the earlier identification `V=b/a = physical lapse ratio` was refuted.

---

## 4. Exact barotropic own-sheet scalar in the strict reference-leaf candidate

For a homogeneous minimally coupled constant-`w` perfect fluid with conserved own-sheet charge magnitude `Q`, the standard reduced Hamiltonian is

\[
\boxed{H_w[N]=NQ a^{-3w}.}
\]

Status: `KNOWN_THEOREM` for the usual homogeneous barotropic reduction; dust and radiation endpoints suffice for the source test.

Therefore the strict oriented two-sector matter block on the source common-time slice is

\[
\boxed{
C_{m,*}^{(w)}[N]
=N\left(Q_+a^{-3w}-Q_-b^{-3w}\right).
}
\]

Status: `PROVED_HERE` from the definition of `C_*`, same-vector descriptor magnitude one and own-sheet minimal matter.

For dust,

\[
\boxed{C_{m,*}^{dust}=N(Q_+-Q_-).}
\]

Status: `PROVED_HERE`.

For radiation,

\[
\boxed{C_{m,*}^{rad}=N\left(\frac{Q_+}{a}-\frac{Q_-}{b}\right).}
\]

Status: `PROVED_HERE`.

---

## 5. Published radiation target

The source-audited Janus radiation factor is

\[
\boxed{V=b/a}
\]

on the plus equation.

Status: `SOURCE_JANUS` (main-text radiation compatibility; the reversed Appendix-A assignment was independently shown inconsistent with the displayed conservation law).

Using the positive own-sheet minus charge magnitude

\[
-\rho_-b^4=Q_->0,
\]

the published plus cross density becomes

\[
V\frac{b^3}{a^3}\rho_-
=\frac ba\frac{b^3}{a^3}\left(-\frac{Q_-}{b^4}\right)
=-\frac{Q_-}{a^4}.
\]

Status: `PROVED_HERE` rewrite of the `SOURCE_JANUS` source.

After multiplication by the plus spatial volume `a^3`, the source-audited parent/Friedmann target is therefore

\[
\boxed{
C_{m,J}^{rad}[N]
=N\frac{Q_+-Q_-}{a}.
}
\]

Status: `PROVED_HERE`.

---

## 6. Exact no-go for `C_*` as the published radiation source completion

Subtract the target from the strict reference-leaf matter scalar:

\[
\boxed{
C_{m,*}^{rad}-C_{m,J}^{rad}
=NQ_-\left(\frac1a-\frac1b\right).
}
\]

Status: `PROVED_HERE`.

For a generic two-population branch with

\[
Q_->0,
\qquad
a\neq b,
\]

the difference is nonzero.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: the strict reference-leaf candidate }C_*
\texttt{ with direct own-sheet matter substitution and the same-vector common-time descriptor reproduces the exact published Janus radiation Friedmann source on a nontrivial two-population branch.}
}
\]

Scope: the statement refutes this source-completion interpretation of `C_*`; it does **not** refute the reference-leaf kinematics, anti-symplectic grading, fixed off-slice section, or the previously proved HDA residual cancellations in their tested perturbative classes.

This distinction is essential.

---

## 7. Why dust passed and radiation fails

Dust has

\[
H_d=NQ,
\]

independent of the spatial scale factor.

Therefore replacing `a` by `b` in the own-sheet minus block has no effect on the homogeneous scalar coefficient.

Status: `PROVED_HERE`.

Radiation instead has

\[
H_r=NQ/a,
\]

so direct own-sheet substitution remembers which spatial metric carries the radiation charge.

Status: `PROVED_HERE`.

Thus the earlier dust PASS did not test the missing stress pullback; it was structurally blind to it.

Status: `PROVED_HERE`.

---

## 8. Minimal exact source correction required by radiation

To repair the strict radiation scalar one must add

\[
\boxed{
\Delta C_{rad}
:=C_{m,J}^{rad}-C_{m,*}^{rad}
=NQ_-\left(\frac1b-\frac1a\right).
}
\]

Status: `PROVED_HERE`.

Equivalently, after the four-volume determinant factor is separated, the oriented minus radiation source requires the scalar pullback

\[
\boxed{\Upsilon_{rad}=\Omega,\qquad \Omega:=b/a.}
\]

Status: `PROVED_HERE` source dictionary / `SOURCE_JANUS` endpoint.

At first order around the common branch,

\[
\Omega=1-2\varepsilon r+O(\varepsilon^2),
\]

so

\[
\boxed{\upsilon_1=-2r.}
\]

Status: previous/current `PROVED_HERE`.

---

## 9. Isotropic stress space and the dust/radiation basis

For an isotropic stress tensor relative to the homogeneous normal, define

\[
\boxed{\rho:=T_{\mu\nu}n^\mu n^\nu,}
\qquad
\boxed{S:=q^{\mu\nu}T_{\mu\nu}=3p.}
\]

Status: definitions.

Represent the stress by

\[
\boxed{v:=\begin{pmatrix}\rho\\S\end{pmatrix}.}
\]

Dust lies on the vector

\[
\boxed{d:=\begin{pmatrix}1\\0\end{pmatrix},}
\]

whereas radiation lies on

\[
\boxed{r:=\begin{pmatrix}1\\1\end{pmatrix}}
\]

because `S=3p=rho` for `p=rho/3`.

Status: `PROVED_HERE`.

The vectors `d,r` form a basis of the two-dimensional isotropic stress space.

Status: `PROVED_HERE`.

---

## 10. Unique linear dust/radiation source transport

The functional chain rule is linear in the matter stress tensor at fixed gravitational state.

Status: `KNOWN_THEOREM`.

Therefore ask for a linear map `M_Omega` on isotropic stress space satisfying

\[
\boxed{\mathsf M_\Omega d=d}
\]

and

\[
\boxed{\mathsf M_\Omega r=\Omega r.}
\]

The two basis vectors fix the map uniquely.

Status: `PROVED_HERE`.

Decompose any isotropic stress as

\[
\boxed{
v=(\rho-S)d+Sr.}
\]

Status: `PROVED_HERE`.

Hence

\[
\mathsf M_\Omega v
=(\rho-S)d+\Omega Sr.
\]

and therefore

\[
\boxed{
\mathsf M_\Omega
=\begin{pmatrix}
1 & \Omega-1\\
0 & \Omega
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

Equivalently,

\[
\boxed{
\rho_X=\rho+(\Omega-1)S,
\qquad
S_X=\Omega S.
}
\]

Status: `PROVED_HERE`.

For dust `S=0`, this gives identity transport.  For radiation `S=rho`, it gives

\[
(\rho_X,S_X)=\Omega(\rho,S).
\]

Status: `PROVED_HERE`.

Thus the exact dust and radiation Janus factors can be encoded by one **EOS-independent linear source map**; no species label is needed at this abstract isotropic level.

Status: `PROVED_HERE`.

---

## 11. Projector form

Define the radiation projector

\[
\boxed{
P_R
:=\begin{pmatrix}
0&1\\
0&1
\end{pmatrix}.
}
\]

Then

\[
\boxed{P_R^2=P_R.}
\]

Status: `PROVED_HERE`.

It extracts the radiation-like component:

\[
P_Rv=S\,r.
\]

Status: `PROVED_HERE`.

The dust projector is

\[
\boxed{P_D:=I-P_R}
\]

and gives

\[
P_Dv=(\rho-S)d.
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\mathsf M_\Omega
=P_D+\Omega P_R
=I+(\Omega-1)P_R.
}
\]

Status: `PROVED_HERE`.

Since `P_R` is idempotent,

\[
\boxed{
\mathsf M_\Omega
=e^{(\ln\Omega)P_R}
}
\]

for positive `Omega` on the chosen logarithm branch.

Status: `PROVED_HERE`.

This is a simple scale-ratio representation on isotropic source space.

---

## 12. Exact composition and sheet reciprocity

Using `P_R^2=P_R`,

\[
\begin{aligned}
\mathsf M_{\Omega_2}\mathsf M_{\Omega_1}
&=(P_D+\Omega_2P_R)(P_D+\Omega_1P_R)\\
&=P_D+\Omega_2\Omega_1P_R.
\end{aligned}
\]

Thus

\[
\boxed{
\mathsf M_{\Omega_2}\mathsf M_{\Omega_1}
=\mathsf M_{\Omega_2\Omega_1}.
}
\]

Status: `PROVED_HERE`.

In particular,

\[
\boxed{
\mathsf M_{\Omega}^{-1}
=\mathsf M_{\Omega^{-1}}.
}
\]

Status: `PROVED_HERE`.

Since exchanging the two FLRW scale factors sends

\[
\Omega=b/a\longmapsto a/b=\Omega^{-1},
\]

the source transport has the correct exact reciprocal composition law.

Status: `PROVED_HERE`.

This is a nontrivial positive structural clue.

---

## 13. Covariant isotropic projector form

On the homogeneous comoving isotropic subspace define

\[
\boxed{
\mathcal R[T]_{\mu\nu}
:=S\left(n_\mu n_\nu+\frac13q_{\mu\nu}\right).
}
\]

Status: definition on the chosen isotropic `3+1` decomposition.

Its energy density is `S` and its spatial stress trace is also `S`, so it is radiation-like/traceless in four dimensions.

Status: `PROVED_HERE`.

Moreover, for isotropic `T`,

\[
\boxed{\mathcal R^2[T]=\mathcal R[T].}
\]

Status: `PROVED_HERE`.

Therefore the source map can be written

\[
\boxed{
\mathcal M_\Omega[T]
=T+(\Omega-1)\mathcal R[T].
}
\]

Status: `PROVED_HERE` on the isotropic comoving subspace.

This formula makes the physical split transparent:

- the dust-like traceful component is unchanged;
- the radiation-like traceless component receives the extra factor `Omega`.

No claim is made here that this simple projector is the correct generic anisotropic `3+1` extension.

Status: scope statement.

---

## 14. First-order source coefficient

With

\[
\Omega=1-2\varepsilon r+O(\varepsilon^2),
\]

one has

\[
\boxed{
\mathsf M_\Omega
=I-2\varepsilon r P_R+O(\varepsilon^2).
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\delta\rho_X=-2\varepsilon r\,S.
}
\]

Status: `PROVED_HERE`.

For dust, `S=0`, so the correction vanishes.

For radiation, `S=rho`, so

\[
\boxed{
\delta\rho_X=-2\varepsilon r\rho,
}
\]

which is exactly the previously isolated coefficient `upsilon_1=-2r`.

Status: `PROVED_HERE`.

This identifies the missing homogeneous chain-rule term as a pressure/spatial-trace response, not an independent lapse rescaling.

---

## 15. Mixtures of dust and radiation are automatically handled

For a mixture

\[
T=T_d+T_r
\]

with

\[
S_d=0,
\qquad
S_r=\rho_r,
\]

linearity gives

\[
\boxed{
\mathcal M_\Omega[T_d+T_r]
=T_d+\Omega T_r.
}
\]

Status: `PROVED_HERE` on the isotropic comoving subspace.

Thus the abstract projector transport does **not** require species-dependent couplings to distinguish dust and radiation: their tensor structures already distinguish them.

Status: `PROVED_HERE`.

This is preferable to any post-hoc EOS label inserted into the gravitational readout.

---

## 16. Correction to the general constant-`w` extrapolation

A previous homogeneous Bianchi calculation proved that **if** the cross source is assumed to remain a scalar multiple of the same perfect-fluid EOS line for a fixed constant `w`, then conservation fixes

\[
\boxed{\Upsilon_w=\Omega^{3w}.}
\]

Status: prior `PROVED_HERE` inside that restricted EOS-preserving ansatz.

Do not silently strengthen this into a universal chain-rule law for all `w`.

At fixed geometry, the chain-rule adjoint is linear in `T`.

Status: `KNOWN_THEOREM`.

Every constant-`w` isotropic fluid defines a line

\[
v_w=(1,3w)^T.
\]

If one universal linear operator were to preserve **every** EOS line and act as

\[
\mathsf L v_w=\Omega^{3w}v_w
\]

for a continuum of `w`, then a two-dimensional linear operator would possess a continuum of eigenvectors with generally distinct eigenvalues.

That is impossible unless the operator is proportional to the identity, in which case all eigenvalues are equal.

Status: `KNOWN_THEOREM` / elementary linear algebra, applied here.

For `Omega != 1`, the values `Omega^(3w)` are not all equal.

Therefore

\[
\boxed{
\texttt{REFUTED: one universal linear chain-rule source operator both preserves every constant-}w\texttt{ EOS line and realizes }\Upsilon_w=\Omega^{3w}\texttt{ for a continuum of }w\texttt{ on a nontrivial branch.}
}
\]

Status: `REFUTED` under the stated universal-linear/EOS-preserving assumptions.

There is no conflict with the earlier Bianchi theorem: that theorem was conditional on choosing one EOS-preserving scalar-multiple ansatz at a time.

For the actual source-audited endpoints dust and radiation, the projector map `M_Omega` gives one universal linear solution.

Status: `PROVED_HERE`.

---

## 17. Relation to the earlier algebraic metric-Jacobian no-go

The previous FLRW metric-Jacobian calculation found that exact dust+radiation source matching would require

\[
(A,B,C,D)=(1,1-\Omega,0,\Omega)
\]

for a zero-derivative map `(N,a)->(M,b)`.

Status: prior `PROVED_HERE`.

The corresponding source matrix is exactly `M_Omega` above.

Status: `PROVED_HERE` by comparison.

But the same pass proved that this Jacobian is not realized by a smooth nontrivial zero-derivative metric map through the common branch while retaining the desired canonical lapse structure.

Status: prior `REFUTED`.

Thus:

\[
\boxed{
\text{the desired source transport is algebraically clean and reciprocal, but it is not the Jacobian adjoint of the naive algebraic metric readout.}
}
\]

Status: `PROVED_HERE`.

This is exactly the sort of distinction the project has repeatedly encountered between an attractive reduced relation and an integrable parent reconstruction.

---

## 18. Consequence for the reference-leaf program

The fixed reference-leaf construction remains valuable because it supplies:

- a gauge-even / physical-odd differential;
- a closure-independent off-slice extension;
- a same-parent-vector descriptor map;
- local second-order HDA PASS results in the tested class;
- no extra gravitational canonical pair.

Status: prior `PROVED_HERE`.

But the simple scalar

\[
C_G+C_+^m+\widehat C_-^m[\Phi_*;g_-]
\]

is not enough for exact Janus radiation.

Status: `REFUTED` by Section 6.

Any surviving reference-leaf completion must therefore be upgraded from **direct canonical substitution** to a genuinely variational/Legendre chain-rule construction whose normal response produces, on the homogeneous isotropic sector,

\[
\boxed{
(Dg_-)^\dagger T_-
\quad\leadsto\quad
J\,\mathcal M_\Omega[T_-]
}
\]

rather than merely `J T_-`.

Status: `PROVED_HERE` as the required target; existence `OPEN`.

---

## 19. Why another ordinary auxiliary pair is not the answer

The already-proved one-pair Cartan/Holst theorem shows that a regular pure-gravity auxiliary pair either:

- is holonomic and symplectically inert;
- changes only the skew reduced symplectic structure and does not cure the symmetric mixed obstruction;
- or, if algebraically solved, is forced out of the metric by independent dust+radiation matter-independence;
- or becomes matter-dependent and abandons the strict architecture.

Status: previous `PROVED_HERE` / `REFUTED`.

Therefore the projector source transport should **not** be implemented by simply declaring a new independent soldering scalar.

Status: research consequence `PROVED_HERE` under the accumulated no-go assumptions.

---

## 20. Revised P0 frontier

The next falsifier is now narrower.

Construct, or rule out, a **normal-redressed pseudodifferential/relational variational readout** based on the already-fixed reference gauge connection such that:

\[
\boxed{
\text{homogeneous isotropic source adjoint}
=J\,\mathcal M_\Omega
=J\,[I+(\Omega-1)P_R].
}
\]

Requirements:

1. one gravitational phase space;
2. no independent soldering canonical pair;
3. exact own-sheet minimal matter equations;
4. source map linear in `T` and universal across dust+radiation mixtures;
5. same-vector descriptor and common-time source benchmark;
6. affine/projectable parent lapse after the Legendre transform;
7. preserved first-class scalar/HDA closure;
8. no new homogeneous gravitational Cauchy datum.

Status: `OPEN`.

The old bare nonlocal geometric-`K` Route B is already refuted by lapse-projectability unless its velocity kernel is normal-redressed.  Therefore the most specific remaining possibility is the **normal-redressed Route B / reference-leaf variational lift**, not another algebraic or ordinary auxiliary construction.

Status: accumulated `PROVED_HERE` restrictions; existence `CONJECTURE`.

---

## Claim-status summary

- `SOURCE_JANUS`: common-time FLRW metrics and radiation factor `V=b/a` in the compatible main-text equations.
- `PROVED_HERE`: same-vector descriptor magnitude is one in that homogeneous source gauge.
- `PROVED_HERE`: the strict reference-leaf candidate gives `Q_+/a-Q_-/b` for radiation.
- `PROVED_HERE`: the source-audited Janus target is `(Q_+-Q_-)/a`.
- `REFUTED`: strict direct-substitution `C_*` reproduces exact published Janus radiation on generic `Q_->0`, `a!=b` branches.
- `PROVED_HERE`: the required correction is `N Q_-(1/b-1/a)`.
- `PROVED_HERE`: the unique linear isotropic dust/radiation transport is `M_Omega=[[1,Omega-1],[0,Omega]]`.
- `PROVED_HERE`: `M_Omega=P_D+Omega P_R=exp[(ln Omega)P_R]`.
- `PROVED_HERE`: `M_Omega2 M_Omega1=M_(Omega2 Omega1)` and `M_Omega^-1=M_(Omega^-1)`.
- `PROVED_HERE`: first-order missing density correction is `-2 epsilon r S`, hence zero for dust and exactly the radiation target for `S=rho`.
- `PROVED_HERE`: dust+radiation mixtures are transported correctly without species labels at the isotropic source level.
- `REFUTED`: one universal linear source operator preserves every constant-`w` EOS line and yields `Omega^(3w)` for a continuum of `w` when `Omega!=1`.
- `REFUTED`: reopening a generic one-pair regular Cartan/Holst soldering auxiliary as the next minimal repair.
- `OPEN`: normal-redressed pseudodifferential/reference-leaf variational lift realizing `J M_Omega` with one first-class parent scalar.
