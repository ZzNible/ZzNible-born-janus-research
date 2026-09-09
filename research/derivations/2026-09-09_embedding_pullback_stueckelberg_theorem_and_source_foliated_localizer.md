# Embedding pullback Stueckelberg theorem and source-foliated localizer

**Date:** 2026-09-09

## Executive result

The previous pass refuted the tempting identification

\[
\text{canonical section clock}
\equiv
\text{ordinary same-base spacetime scalar}.
\]

This pass constructs the clean replacement.

There is an **exact local embedding/Stueckelberg theorem** on the enlarged source--target description:

1. start from any local canonical parent `(Gamma,Omega,C_A)`;
2. add embedding coordinates `X^mu(sigma)` and momenta `P_mu(sigma)` as a trivial gauge sector;
3. transport the parent variables by a local family of canonical section maps `U_X`;
4. the trivial constraints `P_mu≈0` become

\[
\boxed{J_\mu=P_\mu-K_\mu[X,z]\approx0},
\]

where the connection `K_mu` obeys the exact Maurer--Cartan flatness equation;
5. therefore `J_mu` are first-class and remove exactly the embedding pairs: **zero new physical DOF**;
6. gauge-fixing the three tangential embedding coordinates leaves one normal clock and does not modify the parent Dirac bracket;
7. on that gauge the normal connection begins

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D\!\left[q^{ij}
(\epsilon\partial_jT-T\partial_j\epsilon)\right]
+O(T^2),
}
\]

which is exactly the previously identified HDA compensator.

This result is `PROVED_HERE` locally/formally on the regular embedding patch.

A second important result is that **four embedding fields evade the restricted one-clock affine-gradient obstruction without acquiring a regular kinetic Hessian**.  A pulled-back 4-form is multilinear in the embedding one-forms `dX^mu`; in a `3+1` split it contains exactly one `d tau` and is therefore linear in all embedding velocities.  The cofactor 3-forms

\[
\boxed{
\Sigma_\mu
=\frac1{3!}\epsilon_{\mu\nu\rho\sigma}
 dX^\nu\wedge dX^\rho\wedge dX^\sigma
}
\]

provide local hypersurface/normal data while preserving the degenerate embedding Legendre map.

This identifies a concrete localizer route.  Let the source manifold carry only a **reference foliation label** `tau` (not a physical spacetime scalar) and let

\[
\hat g=X^*g.
\]

Define the source-slice projector from `tau` and `hat g`.  In coordinates adapted to `tau`, its mixed time components vanish identically, so a local elliptic auxiliary action built with this projector contains no `dot a` term.  Its primary constraint is `p_a≈0`; preservation gives the elliptic equation `L a-S≈0`.  If `L` is invertible on the declared nonzero-mode/boundary patch, the pair is second-class and carries zero propagating DOF.

Thus the **clock/embedding zero-DOF problem is no longer the main P0 obstruction**.  The remaining hard problem is narrower:

\[
\boxed{
\text{construct the full source--target Cartan/Holst + readout + matter 4-form}
\text{ whose gauge-fixed Legendre--Dirac reduction equals the already-proved local BJ parent through }O_2.
}
\]

In particular, the unresolved piece is now the exact spacetime realization of the **localized readout / FP-York operator and own-sheet matter coupling**, not the existence of a zero-DOF embedding clock.

---

# 1. Canonical setup

Let

\[
(\Gamma,\Omega)
\]

be the already-constructed local Born--Janus parent phase space after the elliptic second-class localization, with the single parent constraint set

\[
C_A=(C,D_i,G_{IJ},\ldots)
\]

and two independent own-sheet matter sectors.

On the tested local regular patch,

\[
\{C[N],C[M]\}_D
=D[\beta(N,M)]+O(\varepsilon^3)
\]

with the previously declared assumptions.

Status: previous `PROVED_HERE` through `O_2`.

Now enlarge by an embedding cotangent bundle

\[
\boxed{
\Gamma_{emb}=\Gamma\times T^*\mathrm{Emb}(\mathcal S,M)
}
\]

with local coordinates

\[
X^\mu(\sigma),\qquad P_\mu(\sigma),
\]

and

\[
\boxed{
\{X^\mu(\sigma),P_\nu(\sigma')\}
=\delta^\mu_\nu\delta(\sigma,\sigma').
}
\]

Before any dressing, impose the trivial constraints

\[
\boxed{P_\mu\approx0.}
\]

They are first-class and add zero physical DOF.

Status: `PROVED_HERE`.

---

# 2. Parameter-dependent canonical section transport

Let `U_X` be a local family of canonical maps on the parent factor, representing transport from a reference embedding/section to `X`.

For any parent functional `F`, define

\[
F_X:=U_XF.
\]

Define the Hamiltonian connection `K_mu` by

\[
\boxed{
\frac{\delta F_X}{\delta X^\mu(\sigma)}
=\{F_X,K_\mu(\sigma)\}_D.
}
\]

Status: definition on any local canonical chart where such a smooth canonical family exists.

Commutativity of the embedding coordinate derivatives gives

\[
0=
\left[
\frac{\delta}{\delta X^\mu},
\frac{\delta}{\delta X^\nu}
\right]F_X.
\]

Using the Hamiltonian representation above and Jacobi yields

\[
\boxed{
\frac{\delta K_\nu}{\delta X^\mu}
-\frac{\delta K_\mu}{\delta X^\nu}
+\{K_\mu,K_\nu\}_D
=0.
}
\]

This is the functional Maurer--Cartan flatness identity.

Status: `PROVED_HERE`.

---

# 3. Exact embedding constraints

Define

\[
\boxed{
J_\mu(\sigma)
=P_\mu(\sigma)-K_\mu(\sigma).
}
\]

With the convention

\[
\{F_X,P_\mu\}
=\frac{\delta F_X}{\delta X^\mu},
\]

one has

\[
\boxed{
\{F_X,J_\mu\}=0.
}
\]

Moreover,

\[
\begin{aligned}
\{J_\mu,J_\nu\}
&=
\frac{\delta K_\nu}{\delta X^\mu}
-\frac{\delta K_\mu}{\delta X^\nu}
+\{K_\mu,K_\nu\}_D\\
&=0.
\end{aligned}
\]

Therefore

\[
\boxed{J_\mu\text{ are first-class locally}.}
\]

Status: `PROVED_HERE`.

For transported parent constraints

\[
C_{A,X}=U_XC_A,
\]

one likewise obtains

\[
\boxed{
\{C_{A,X},J_\mu\}=0.
}
\]

The parent algebra among the `C_{A,X}` is just the canonical image of the original parent algebra.

Status: `PROVED_HERE`.

Thus the embedding gauge is an **auxiliary Stueckelberg redundancy commuting with the transported parent gauge**, not a second gravitational phase space and not a second independent spin-2 HDA.

---

# 4. DOF count

At each spatial point the four embedding coordinates add

\[
4\text{ configuration variables}+4\text{ momenta}=8
\]

phase-space dimensions.

The four first-class constraints `J_mu` remove

\[
2\times4=8
\]

phase-space dimensions.

Hence

\[
\boxed{\Delta N_{phys}^{emb}=0.}
\]

Status: `PROVED_HERE` on the regular rank patch.

This is an exact local canonical count, not only an `O_2` perturbative count.

---

# 5. Tangential embedding gauge and reduction to one clock

Choose a regular spatial embedding gauge

\[
\boxed{
\chi^i(\sigma)
=X^i(\sigma)-\sigma^i
\approx0.
}
\]

Then

\[
\boxed{
\{\chi^i(\sigma),J_j(\sigma')\}
=\delta^i_j\delta(\sigma,\sigma')
}
\]

on the regular patch, modulo the already-declared local coordinate conventions.

Thus `(chi^i,J_i)` is a gauge-fixing/first-class pair and becomes second-class after gauge fixing.

For any two functionals `F(z),G(z)` independent of the embedding variables,

\[
\{F,\chi^i\}=0,
\qquad
\{\chi^i,G\}=0.
\]

Therefore the Dirac correction from eliminating `(chi^i,J_i)` vanishes:

\[
\boxed{
\{F,G\}_{D,emb-spatial}=\{F,G\}_D.
}
\]

Status: `PROVED_HERE`.

Hence spatial embedding gauge fixing does **not** deform the already-tested Born--Janus parent bracket.

After this reduction only the normal embedding coordinate remains.  Write locally

\[
\boxed{
X^0(\tau,\sigma)=\tau+T(\tau,\sigma).
}
\]

The remaining embedding constraint is

\[
\boxed{J_T=P_T-K_T.}
\]

This is precisely the previous one-clock canonical architecture.

Status: `PROVED_HERE` locally.

---

# 6. Recovering the HDA clock connection

Take, on the reference embedding patch, a local canonical normal transport

\[
U_T=e^{\operatorname{ad}_{G(T)}},
\qquad
\operatorname{ad}_G F:=\{F,G\}_D,
\]

with leading generator

\[
G(T)=C[T].
\]

For a variation `delta T=epsilon`, the logarithmic derivative of the exponential gives

\[
\boxed{
K_T[\epsilon]
=\delta G
+\frac12\{\delta G,G\}_D
+\frac1{6}\{\{\delta G,G\}_D,G\}_D
+\cdots.
}
\]

Status: `PROVED_HERE` as the standard derivative of a canonical exponential in the declared convention.

At first nontrivial order,

\[
\delta G=C[\epsilon],
\qquad
G=C[T].
\]

Using the parent HDA convention

\[
\boxed{
\{C[N],C[M]\}_D
=D[q^{ij}(N\partial_jM-M\partial_jN)]
}
\]

at the reference order gives

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D\!\left[
q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)
\right]
+O(T^2).
}
\]

Status: `PROVED_HERE` in the local reference-HDA convention.

This is important: beyond linear order the embedding clock connection is **not just the scalar constraint**.  The HDA forces a tangential/spatial-Diff compensator.

That is exactly the canonical version of the tilted-embedding geometry found previously.

---

# 7. Abelian embedding constraints versus non-Abelian HDA

The parent normal constraints satisfy

\[
\{C,C\}\sim D,
\]

so naive normal deformations do not commute.

Nevertheless the coordinate embedding constraints satisfy

\[
\boxed{\{J_T(x),J_T(y)\}=0}
\]

locally in a flat embedding-coordinate chart.

There is no contradiction.  The higher terms in `K_T`, beginning with the spatial-Diff compensator above, are precisely the connection terms needed to flatten the HDA algebroid in embedding-coordinate space.

Status: `PROVED_HERE`.

This gives a geometric interpretation of the previous Maurer--Cartan construction: `J_T` is the flat-coordinate lift of the curved HDA normal-deformation algebra.

---

# 8. Pullback theorem for a target 4-form

Let `L[Phi]` be any local target 4-form on spacetime `M`.

For an embedding map

\[
X:\mathcal S\to M,
\]

define

\[
\boxed{
S_X[\Phi,X]=\int_{\mathcal S}X^*L[\Phi].
}
\]

Let a variation of `X` be represented by a target vector field `xi` along the image:

\[
\delta X=\xi\circ X.
\]

Then

\[
\delta_X(X^*L)
=X^*(\mathcal L_\xi L).
\]

By Cartan's identity,

\[
\mathcal L_\xi L
=d(i_\xi L)+i_\xi(dL).
\]

Because `L` is a top 4-form on a 4-manifold,

\[
dL=0
\]

identically as a 5-form.  Therefore

\[
\boxed{
\delta_XS_X
=\int_{\partial\mathcal S}X^*(i_\xi L).
}
\]

For compact-support embedding variations or the fixed boundary prescription used in the project,

\[
\boxed{\delta_XS_X=0.}
\]

Status: `PROVED_HERE`.

Thus a pure pullback embedding is an exact zero-equation/gauge redundancy modulo boundary.

This is the covariant-action counterpart of the trivial canonical `P_mu≈0` extension.

---

# 9. Exact source--target dressing identity

For any target tensor field `Phi`, define the pulled-back/source field

\[
\boxed{\widehat\Phi=X^*\Phi.}
\]

Under

\[
\delta X=\xi\circ X,
\qquad
\delta\Phi=-\mathcal L_\xi\Phi,
\]

one has

\[
\boxed{\delta\widehat\Phi=0}
\]

exactly.

Status: `PROVED_HERE`.

Therefore any source action written only in terms of the hatted fields, source auxiliaries and fixed source-label structures has an exact embedding/Stueckelberg gauge symmetry when rewritten in `(X,Phi)` variables.

Status: `PROVED_HERE`.

This is the exact source--target version of the finite-order canonical dressing `U_X`.

It is not the same as declaring `T` to be an ordinary scalar under the original parent Diff.  The embedding coordinates are independent source--target map variables.

---

# 10. Multilinearity of 4-forms and degenerate embedding velocities

Write a target 4-form locally as

\[
L
=\frac1{4!}L_{\mu\nu\rho\sigma}(X,\Phi,\partial\Phi,\ldots)
 dx^\mu\wedge dx^\nu\wedge dx^\rho\wedge dx^\sigma.
\]

Its pullback is

\[
X^*L
=\frac1{4!}L_{\mu\nu\rho\sigma}(X,\ldots)
 dX^\mu\wedge dX^\nu\wedge dX^\rho\wedge dX^\sigma.
\]

Choose source coordinates `(tau,sigma^a)`.  Since

\[
d\tau\wedge d\tau=0,
\]

exactly one of the four factors can contribute a `dot X^mu d tau` term.

Hence the pullback density is linear in the embedding velocities:

\[
\boxed{
\mathcal L_X
=\dot X^\mu\,\mathcal K_\mu
(X,\partial_aX,\Phi,\ldots)
}
\]

up to source total derivatives/boundary choices.

Therefore

\[
\boxed{
\frac{\partial^2\mathcal L_X}
{\partial\dot X^\mu\partial\dot X^\nu}=0.
}
\]

Status: `PROVED_HERE` for the pullback representation.

This gives an exact geometric reason that embedding variables can have primary constraints instead of regular kinetic equations.

---

# 11. Cofactor 3-forms

Define

\[
\boxed{
\Sigma_\mu
:=\frac1{3!}\epsilon_{\mu\nu\rho\sigma}
 dX^\nu\wedge dX^\rho\wedge dX^\sigma.
}
\]

If

\[
V_X:=dX^0\wedge dX^1\wedge dX^2\wedge dX^3,
\]

then

\[
\boxed{
dX^\kappa\wedge\Sigma_\mu
=\delta^\kappa_\mu V_X.
}
\]

Status: `PROVED_HERE`.

On a source time slice `tau=const`, the pullback

\[
\iota_\Sigma^*\Sigma_\mu
\]

depends only on the spatial embedding gradients `partial_aX` because every `d tau` component drops out on the slice.

Status: `PROVED_HERE`.

Thus the embedding sector can supply a local oriented hypersurface element / densitized normal covector without introducing a regular clock velocity Hessian.

With the target metric one may normalize the corresponding normal on a regular timelike/spacelike embedding patch.

Status: `PROVED_HERE` locally.

---

# 12. Scope correction to the previous affine-clock criterion

The previous one-clock pass showed that in a **single ordinary clock field** ansatz, a primary relation of the simple form

\[
P_T-K_T(Z)=0
\]

requires an affine clock-velocity structure, schematically

\[
dT\wedge K_3,
\]

with `K_3` independent of the same `dT` in that minimal class.

That statement remains valid in its declared one-clock class.

However it is **not universal** once a full embedding coframe `dX^mu` is available.

The 3-form coefficient of `dot X^mu` may depend on the spatial embedding gradients through the cofactor forms `Sigma_mu` while the full 4-form remains linear in all embedding velocities.

Therefore:

\[
\boxed{
\texttt{REFUTED as a universal claim: exact zero-DOF 4D embedding locality requires a }K_3
\texttt{ independent of all embedding gradients.}
}
\]

The minimal one-clock theorem is not refuted; its multi-embedding escape is now explicit.

---

# 13. Source-foliated elliptic localizer

Let the source manifold carry a reference time label

\[
\tau:\mathcal S\to\mathbb R,
\qquad d\tau\neq0.
\]

`tau` is **not** introduced as a physical spacetime scalar; it is a source/parameter-space foliation label.

Let

\[
\boxed{\widehat g=X^*g}
\]

be the pulled-back parent/source metric.

Define

\[
Y=\widehat g^{AB}\partial_A\tau\partial_B\tau<0,
\]

\[
\boxed{
\widehat n_A
=-\frac{\partial_A\tau}{\sqrt{-Y}},
\qquad
\widehat h^{AB}
=\widehat g^{AB}+\widehat n^A\widehat n^B.
}
\]

In coordinates adapted to the source label `tau`, the standard ADM identities give

\[
\boxed{
\widehat h^{\tau\tau}=0,
\qquad
\widehat h^{\tau a}=0.
}
\]

Status: `PROVED_HERE`.

Hence a local auxiliary action of the self-adjoint schematic form

\[
\boxed{
S_{ell}[a;\widehat z]
=\int_{\mathcal S}\mathrm{vol}_{\widehat g}
\left[
-\frac12\widehat h^{AB}
(\nabla_Aa)^T M(\widehat z)(\nabla_Ba)
-\frac12a^TV(\widehat z)a
+a^TS(\widehat z)
\right]
}
\]

contains no `partial_tau a` term in the principal auxiliary kinetic part.

Status: `PROVED_HERE` for this declared self-adjoint localizer class.

Its canonical auxiliary momentum therefore satisfies

\[
\boxed{p_a\approx0}
\]

as a primary constraint.

Preservation gives

\[
\boxed{
\Theta_a
=\mathcal L_{ell}[\widehat z]a-S[\widehat z]
\approx0.
}
\]

If `L_ell` is invertible on the declared nonzero-mode/fixed-boundary patch,

\[
\{p_a,\Theta_a\}
=-\mathcal L_{ell}
\]

is invertible and the pair is second-class.

Therefore

\[
\boxed{\Delta N_{phys}^{ell}=0.}
\]

Status: `PROVED_HERE` in the self-adjoint regular localizer class.

For a non-self-adjoint localizer one may introduce a multiplier/adjoint auxiliary; zero-DOF then requires a separate Dirac-rank audit and is not promoted here.

---

# 14. Why the old bare-clock witness no longer applies

The previous bare-clock no-go used a **dynamical same-base scalar** `T` to define

\[
n(T),\quad h(T)
\]

and found an independent nonzero clock Euler equation even when the auxiliary equations held.

Here the projector is defined by the fixed source label `tau` and the pulled-back metric `hat g`.

There is no Euler--Lagrange equation for `tau`.

The gauge variables are the embeddings `X^mu`, and the exact Stueckelberg transformation acts simultaneously on `X` and the target fields so that

\[
\boxed{\delta\widehat g=0}
\]

and likewise for all dressed source fields.

Therefore the previous `E_T != 0` witness is outside the present class.

Status: `PROVED_HERE` as a scope distinction.

This does not by itself prove full parent Diff invariance of the Born--Janus localizer; that remains tied to the parent HDA/readout construction.

---

# 15. Exact embedding gauge versus parent physical gauge

Two local gauge actions must be distinguished.

### A. Parent physical gauge

The transported parent constraints

\[
C_{A,X}=U_XC_A
\]

act on the physical parent variables and obey the already-tested single HDA/Lorentz structure.

The embedding coordinates may be chosen inert under this canonical representative.

### B. Embedding/Stueckelberg gauge

The constraints

\[
J_\mu=P_\mu-K_\mu
\]

move the embedding coordinates and compensate by inverse transport of the parent variables so that the dressed/source fields are invariant.

Because `J_mu` contain `P_mu` while the parent constraints do not,

\[
\boxed{
\text{the two gauge distributions are independent on the enlarged phase space.}
}
\]

Status: `PROVED_HERE` locally.

But the `J_mu` sector removes only the artificially introduced embedding coordinates; it carries no independent gravitational Cauchy data.

Thus this is not `Diff_+ x Diff_-` acting on two physical metric sectors.

---

# 16. Differential-form / Iyer--Wald bridge

For a diffeomorphism-covariant local 4-form `L`, the Iyer--Wald current is

\[
\boxed{
J_\xi
=\Theta(\Phi,\mathcal L_\xi\Phi)-i_\xi L.
}
\]

Status: `KNOWN_THEOREM`.

On shell it decomposes into a boundary charge form; off shell the standard decomposition contains the diffeomorphism constraints/equations plus an exact form.

Primary source:

- V. Iyer and R. M. Wald, *Some properties of Noether charge and a proposal for dynamical black hole entropy*, Phys. Rev. D **50** (1994) 846, DOI `10.1103/PhysRevD.50.846`.

For the pure Holst/Cartan parent, the embedding connection `K_mu` should be represented by the corresponding bulk diffeomorphism/constraint current plus the fixed boundary representative.

Status for the Born--Janus localized action: `CONJECTURE` until the complete 4D form is written and its Legendre transform checked.

---

# 17. What has actually been solved

The following question is now answered locally:

> Can the observer/embedding clock be introduced as a genuine zero-DOF Stueckelberg sector, with an exact first-class constraint, without turning it into a physical scalar?

Yes.

\[
\boxed{
J_\mu=P_\mu-K_\mu
}
\]

is exactly first-class when `K_mu` is the flat canonical embedding connection, and four embedding pairs add zero physical DOF.

After spatial embedding gauge fixing, this reduces to the previously constructed one-clock

\[
\boxed{J_T=P_T-K_T.}
\]

Status: `PROVED_HERE`.

The clock/embedding **canonical rank problem is therefore solved locally**.

---

# 18. What is not solved

A complete Born--Janus 4D action is still not proved.

The remaining hard items are:

1. construct the full local source--target Cartan/Holst readout `e_±[hat z,a]`, not only the canonical spatial readout;
2. reproduce the exact two own-sheet matter actions from that readout;
3. show the parent physical HDA/Lorentz symmetry of the localizer/readout beyond the current `O_2` patch;
4. identify the precise covariant Noether 3-forms whose canonical pullbacks give `K_mu` and the existing second-class constraints;
5. verify no hidden boundary/zero-mode embedding pair survives;
6. remove or prove harmless the reference-source foliation structure globally;
7. extend the Legendre--Dirac rank result beyond the perturbative regular patch.

Thus the new P0 is narrower than before.

---

# 19. New P0 formulation

The immediate target is:

\[
\boxed{
\begin{array}{c}
\text{Build a source--target local Cartan/Holst + elliptic-localizer + matter action}\
\text{whose embedding sector has the exact }J_\mu=P_\mu-K_\mu\text{ gauge,}\
\text{whose spatial embedding gauge reduces to the one-clock parent,}\
\text{and whose }T=0\text{ gauge reproduces the existing Born--Janus local Dirac parent through }O_2.
\end{array}
}
\]

The first hard falsifier is no longer “does the clock add a scalar?”; that has been answered.

The first hard falsifier is now:

\[
\boxed{
\text{does the proposed 4D readout/localizer action reproduce the already-proved canonical }C_{loc},D_{loc},\theta_I
\text{ under Legendre--Dirac reduction?}
}
\]

If not, the candidate 4D action is `REFUTED` even though the abstract embedding/Stueckelberg sector is sound.

---

# 20. Status ledger for this pass

## `PROVED_HERE`

1. Functional Maurer--Cartan flatness of the embedding canonical connection.
2. Exact first-class constraints `J_mu=P_mu-K_mu` on the extended local embedding chart.
3. Four embedding pairs plus four `J_mu` add zero physical DOF.
4. Gauge fixing the three tangential embedding coordinates leaves the parent bracket unchanged for embedding-independent observables.
5. The remaining normal constraint is the previous one-clock `J_T`.
6. The BCH/HDA connection begins with `C[epsilon] + 1/2 D[q^{-1}(epsilon dT-T d epsilon)]`.
7. Abelian coordinate-embedding constraints coexist consistently with the non-Abelian HDA because the connection compensators flatten the algebroid locally.
8. Variation of the pullback of a target top 4-form under embedding displacement is a boundary term.
9. Exact source--target dressing `hat Phi=X^*Phi` is invariant under embedding displacement plus inverse target transport.
10. A pulled-back 4-form is linear in embedding velocities in a `3+1` split; its embedding velocity Hessian vanishes.
11. Cofactor 3-forms `Sigma_mu` supply local hypersurface/normal data from spatial embedding gradients without a regular embedding kinetic Hessian.
12. The previous one-clock requirement that the 3-form coefficient be independent of the same clock gradient is not universal in the multi-embedding class.
13. A source-foliated self-adjoint elliptic localizer built with `hat h^{AB}` has no auxiliary time derivative and gives the regular second-class pair `(p_a,L a-S)` with zero auxiliary DOF.
14. The old bare dynamical-clock Euler witness does not apply to a fixed source-label foliation with independent embedding gauge.
15. The embedding gauge is independent of the transported parent gauge on the enlarged phase space because only `J_mu` carries the embedding momenta.

## `REFUTED`

1. The zero-DOF embedding/clock problem itself is still the principal obstruction to a local 4D completion.
2. As a universal statement beyond the one-clock class: an exact local embedding action requires a `K_3` independent of all embedding gradients.

## `KNOWN_THEOREM`

1. Pullback/naturality of differential forms and Cartan's identity.
2. Parametrized-field-theory embedding formalism of Isham--Kuchar.
3. Iyer--Wald covariant Noether current.
4. Torre's global obstruction remains applicable as a scope caveat.

## `CONJECTURE`

1. The full Born--Janus localized Cartan/Holst parent admits a source--target 4-form whose Legendre--Dirac reduction exactly yields the tested local canonical parent through `O_2` and ultimately all orders.
2. The source-foliated elliptic localizer can be completed with full nonlinear readouts and own-sheet matter couplings without introducing a physical preferred foliation.

## `OPEN`

1. Explicit full 4D readout coframes/metrics in source variables.
2. Full matter 4-form and descriptor pull-over match.
3. Exact parent HDA beyond `O_2`.
4. Boundary/zero-mode/global embedding atlas.
5. Full all-order Legendre--Dirac rank.
