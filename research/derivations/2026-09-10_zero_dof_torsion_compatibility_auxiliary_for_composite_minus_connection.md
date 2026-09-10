# Zero-DOF torsion compatibility auxiliary for the composite minus connection

**Date:** 2026-09-10

## Executive result

The previous pass isolated a genuine obstruction:

\[
\boxed{
\text{a nontrivial composite coframe }e_-^I=M^I{}_Je^J
\text{ cannot inherit a universal derivative-free algebraic torsion-free }\omega_-.
}
\]

That obstruction does **not** force a second gravitational connection with its own propagating data.

There is a minimal local first-order compatibility sector

\[
\boxed{
S_{\rm comp}[e_-,\varpi_-,B]
=\int_{\mathcal S} B_I\wedge
\left(de_-^I+\varpi_-{}^I{}_J\wedge e_-^J\right),
}
\]

where

- `varpi_-^{IJ}=-varpi_-^{JI}` is an auxiliary Lorentz connection;
- `B_I` is an auxiliary vector-valued two-form;
- **no curvature term** `R[varpi_-]` is added.

For an invertible coframe the two Euler--Lagrange equations are pointwise regular:

\[
\boxed{T_-^I=0}
\]

fixes `varpi_-` uniquely to the torsion-free spin connection of `e_-`, while

\[
\boxed{e_{-[J}\wedge B_{I]}=0}
\]

fixes

\[
\boxed{B_I=0}
\]

uniquely when no other `varpi_-` coupling is present.

The nontrivial part is the second statement.  The pointwise map

\[
\mathcal L_e:\Omega^2\otimes V\to\Omega^3\otimes\Lambda^2V,
\qquad
B_I\mapsto e_J\wedge B_I-e_I\wedge B_J
\]

is an isomorphism in four dimensions for an invertible coframe.  An explicit injectivity proof is given below; both spaces have dimension `24`.

Therefore the compatibility pair `(varpi_-,B)` has **no independent homogeneous local data**.  It is a generalized auxiliary sector, not a second Palatini/Holst graviton.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The result survives the CMC/York localizer.  If the section action depends algebraically on `varpi_-`, variation of `varpi_-` becomes

\[
\boxed{
\mathcal L_e B+J_\lambda=0,
\qquad
J_\lambda:=\frac{\delta S_{\rm sec}}{\delta\varpi_-},
}
\]

so

\[
\boxed{B=-\mathcal L_e^{-1}J_\lambda}
\]

is still unique, while `T_-=0` still fixes `varpi_-` uniquely.  Thus the compatible minus connection itself still adds zero Cauchy data even in the presence of the localizer.

This resolves one side of the previous fork:

\[
\boxed{
\text{a zero-DOF compatible auxiliary }\omega_-\text{ DOES exist locally.}
}
\]

What it does **not** yet resolve is the symplectic rank of the remaining section multiplier/embedding sector after this compatibility pair is eliminated.  Substituting `varpi_-=omega[e_-]` can reintroduce velocity dependence through the composite coframe.  That is now the next isolated test.

---

## 1. Setup

Let `e_-^I` be the composite minus coframe on the source--target local patch.  It is not an independent second gravitational coframe with its own kinetic term; it is a readout of the one parent state plus zero-DOF reconstruction variables.

Status: Born--Janus completion architecture / `CONJECTURE` globally, tested locally through the previous canonical passes.

Introduce an independent Lorentz-valued one-form only as a compatibility auxiliary:

\[
\boxed{\varpi_-^{IJ}=-\varpi_-^{JI}.}
\]

Introduce a vector-valued two-form

\[
\boxed{B_I\in\Omega^2(\mathcal S)\otimes V^*.}
\]

Define

\[
\boxed{
T_-^I(\varpi_-)
:=de_-^I+\varpi_-{}^I{}_J\wedge e_-^J.
}
\]

The local compatibility four-form is

\[
\boxed{L_{\rm comp}=B_I\wedge T_-^I.}
\]

Status: our construction, not `SOURCE_JANUS`.

---

## 2. Symmetries of the compatibility four-form

Under a local Lorentz transformation,

\[
e_-\mapsto\Lambda e_-,
\qquad
\varpi_-\mapsto
\Lambda\varpi_-\Lambda^{-1}-d\Lambda\Lambda^{-1},
\]

and with

\[
B_I\mapsto(\Lambda^{-1})^J{}_I B_J,
\]

the torsion transforms covariantly and

\[
B_I\wedge T_-^I
\]

is invariant.

Status: `KNOWN_THEOREM` / direct gauge-covariance check.

As a differential four-form on the source manifold it is also source-coordinate covariant.  If `e_-` is a source pullback/readout of target fields, the already-defined embedding transformation can be applied simultaneously.

Status: `PROVED_HERE` at the kinematic transformation level; full Born--Janus action invariance remains `CONJECTURE`.

---

## 3. Variation with respect to `B`: torsion compatibility

Varying `B_I` gives

\[
\delta_BS_{\rm comp}
=\int\delta B_I\wedge T_-^I.
\]

Hence

\[
\boxed{T_-^I=0.}
\]

Status: `PROVED_HERE`.

For an invertible coframe and a Lorentz connection, the torsion-free equation uniquely determines the Levi--Civita spin connection

\[
\boxed{\varpi_-=\omega[e_-].}
\]

Status: `KNOWN_THEOREM` locally for a nondegenerate coframe.

Thus there is no homogeneous auxiliary connection freedom once `e_-` is given.

---

## 4. Variation with respect to `varpi_-`

Using antisymmetry in `IJ`,

\[
\delta_{\varpi}S_{\rm comp}
=\frac12\int\delta\varpi_-^{IJ}\wedge
\left(B_I\wedge e_{-J}-B_J\wedge e_{-I}\right).
\]

Therefore

\[
\boxed{
B_I\wedge e_{-J}-B_J\wedge e_{-I}=0.
}
\]

Since a two-form commutes with a one-form under the wedge sign,

\[
\boxed{
e_{-J}\wedge B_I-e_{-I}\wedge B_J=0.}
\]

Status: `PROVED_HERE`.

---

## 5. Exact injectivity proof for the `B` map

Drop the minus label temporarily and let `{e^I}` be a coframe with dual frame `{E_I}`.

Assume

\[
\boxed{e^J\wedge B_I=e^I\wedge B_J}
\]

for every `I,J`.

Contract with `\iota_{E_J}` and sum over `J`.

For a two-form `B_I` in four dimensions,

\[
\sum_J\iota_{E_J}(e^J\wedge B_I)
=(4-2)B_I=2B_I.
\]

Define the one-form

\[
\boxed{C:=\sum_J\iota_{E_J}B_J.}
\]

On the other side,

\[
\begin{aligned}
\sum_J\iota_{E_J}(e^I\wedge B_J)
&=B_I-e^I\wedge C.
\end{aligned}
\]

Thus

\[
2B_I=B_I-e^I\wedge C,
\]

hence

\[
\boxed{B_I=-e^I\wedge C.}
\]

Substitute this back into the original equation:

\[
e^J\wedge(-e^I\wedge C)
=e^I\wedge(-e^J\wedge C).
\]

Therefore

\[
\boxed{2e^I\wedge e^J\wedge C=0}
\]

for every pair `I,J`.

For a coframe this implies

\[
\boxed{C=0,}
\]

and hence

\[
\boxed{B_I=0.}
\]

Status: `PROVED_HERE`.

The domain has `4 x 6=24` components and the codomain has `6 x 4=24` components, so injectivity implies bijectivity:

\[
\boxed{\mathcal L_e\text{ is a pointwise isomorphism}.}
\]

Status: `PROVED_HERE`.

---

## 6. Zero homogeneous data in the compatibility sector

The coupled algebraic/first-order compatibility equations are

\[
\boxed{
T_-^I=0,
\qquad
\mathcal L_{e_-}B=0.
}
\]

They have the unique local solution

\[
\boxed{
\varpi_-=\omega[e_-],
\qquad
B=0.
}
\]

No boundary condition for an independent wave equation of `varpi_-` or `B` is required because no curvature kinetic term `R[varpi_-]` and no derivative kinetic term for `B` is present.

Therefore

\[
\boxed{
N_{\rm homogeneous}(\varpi_-,B)=0.
}
\]

Status: `PROVED_HERE` on a nondegenerate local coframe patch.

This is the physically relevant DOF statement: the auxiliary connection does not provide a second graviton Cauchy datum.

---

## 7. Adding the scalar York--CMC localizer

On a source foliation `tau=const`, define the internal unit normal from the spatial coframe.  A convenient densitized representative is

\[
\widetilde n_I
=\frac1{3!}\epsilon_{IJKL}\epsilon^{abc}
 e_{-a}^Je_{-b}^Ke_{-c}^L,
\]

with normalized `n_I` on the common-time nondegenerate patch.

Status: `KNOWN_THEOREM` / standard tetrad hypersurface normal construction.

Let

\[
E_-^{aI}:=q_-^{ab}e_{-b}^I.
\]

For an independent Lorentz connection define

\[
\boxed{
\mathcal K_-[e_-,\varpi_-;\tau]
:=E_-^{aI}D_a^{(\varpi_-)}n_{-I}.
}
\]

On the torsion-free compatibility shell,

\[
\boxed{
\mathcal K_-[e_-,\omega[e_-];\tau]
=K_-^{\rm geom}
}
\]

up to the fixed extrinsic-curvature sign convention.

Status: `KNOWN_THEOREM` / standard tetrad form of mean extrinsic curvature.

Importantly, before compatibility elimination `mathcal K_-` is algebraic in the spatial components of `varpi_-`; it contains no derivative of `varpi_-`.

Status: `PROVED_HERE`.

The scalar section condition can therefore be represented as

\[
\boxed{
\chi^S
=-\frac12(\mathcal K_- -\mathcal K_+).
}
\]

Status: candidate localizer definition / `CONJECTURE` as part of the full Born--Janus action.

---

## 8. Compatibility equations with a `varpi_-`-dependent localizer

Let

\[
S_{\rm tot}
=S_{\rm comp}+S_{\rm sec}[e_\pm,\varpi_\pm,\lambda,\ldots]
\]

where `S_sec` contains no `d varpi_-`.

Variation with respect to `B` is unchanged:

\[
\boxed{T_-=0.}
\]

Therefore

\[
\boxed{\varpi_-=\omega[e_-]}
\]

uniquely.

Variation with respect to `varpi_-` becomes

\[
\boxed{
\mathcal L_{e_-}B+J_\lambda=0,
\qquad
J_\lambda:=\frac{\delta S_{\rm sec}}{\delta\varpi_-}.
}
\]

Because `mathcal L_{e_-}` is invertible,

\[
\boxed{
B=-\mathcal L_{e_-}^{-1}J_\lambda
}
\]

is unique.

Status: `PROVED_HERE`.

Thus the CMC coupling does **not** unfreeze an independent connection mode.

---

## 9. General algebraic source, not only CMC

The preceding argument does not depend on the detailed form of `J_lambda`.

For any local additional term whose dependence on `varpi_-` is algebraic,

\[
S_{add}=S_{add}[e_-,\varpi_-,\Xi]
\]

with no `d varpi_-`, the equations are

\[
T_-=0,
\qquad
\mathcal L_eB+J_\Xi=0.
\]

Hence

\[
\boxed{
\varpi_-=\omega[e_-],
\qquad
B=-\mathcal L_e^{-1}J_\Xi.
}
\]

Status: `PROVED_HERE`.

So the zero-homogeneous-data result is robust under algebraic section/readout couplings to the auxiliary connection.

---

## 10. Why this is not a second Palatini/Holst sector

A genuine second first-order gravitational kinetic sector would contain

\[
e_-\wedge e_-\wedge R[\varpi_-]
\]

or an equivalent term with derivatives of `varpi_-` and an independent gravitational symplectic pair.

The compatibility action contains only

\[
\boxed{B\wedge T[e_-,\varpi_-]}
\]

and no `R[varpi_-]`.

Therefore `varpi_-` has no independent curvature evolution equation and no radiative TT connection datum.

Status: `PROVED_HERE` structurally.

Thus

\[
\boxed{
\texttt{REFUTED: introducing any auxiliary compatible minus connection necessarily reintroduces a second spin-2 kinetic sector.}
}
\]

The claim is refuted by the explicit compatibility auxiliary constructed here.

---

## 11. Relation to the previous algebraic-connection no-go

The previous no-go remains fully valid.

It said that for

\[
e_-=Me
\]

a torsion-free compatible connection generically requires derivatives of `M` and cannot be a derivative-free algebraic function of `(e,omega,M)`.

The present construction does **not** contradict this.  The derivative information enters through

\[
de_-^I
\]

inside the torsion constraint.

After elimination,

\[
\varpi_-=\omega[e_-]
\]

contains precisely those derivatives.

Therefore the minimal assumption changed is:

\[
\boxed{
\text{allow a local zero-DOF first-order compatibility auxiliary, not an algebraic inherited connection.}
}
\]

Status: `PROVED_HERE`.

---

## 12. Important remaining symplectic caveat

Although `(varpi_-,B)` has no independent homogeneous data, the term

\[
B_I\wedge de_-^I
\]

contains derivatives of the composite coframe.

If `e_-` depends on independent local readout/section auxiliaries `a`, then

\[
de_-=D_ze_-\,dz+D_ae_-\,da.
\]

After solving

\[
B=-\mathcal L_e^{-1}J_\lambda,
\]

the compatibility sector can therefore induce terms linear in

\[
\dot z,
\qquad
\dot a
\]

with coefficients proportional to the section multipliers.

Status: `PROVED_HERE`.

This can shift the symplectic potential of the **existing** parent/section variables.  It does not create a `varpi_-` graviton, but it means the complete auxiliary Dirac rank cannot be inferred solely from the uniqueness of `(varpi_-,B)`.

Therefore:

\[
\boxed{
\text{connection compatibility problem = solved locally;}
\quad
\text{remaining section symplectic-rank problem = OPEN.}
}
\]

---

## 13. Embedding-gauge interpretation of the remaining risk

The project already possesses a zero-DOF embedding gauge sector

\[
\boxed{J_A=P_A-K_A\approx0}
\]

and a regular York/CMC section condition

\[
\boxed{\chi_A\approx0.}
\]

On a regular FP patch,

\[
\boxed{\det\{\chi_A,J_B\}\neq0.}
\]

Thus `(J_A,chi_A)` is naturally a gauge-generator/gauge-fixing second-class pair.

Status: `PROVED_HERE` locally from the previous embedding and FP passes.

This strongly suggests that the velocity terms induced after compatibility elimination should be interpreted as a change of the embedding-sector symplectic potential rather than a new physical pair.

Status: `CONJECTURE` until the full combined Dirac matrix is written.

The next calculation must test this explicitly rather than relying on interpretation.

---

## 14. Next hard finite calculation

Take the combined local system

\[
\boxed{
S_H[e,\omega]
+S_m^+[g_+,\psi_+]
+S_m^-[g_-,\psi_-]
+S_{embed}[X,P]
+S_{comp}[e_-,\varpi_-,B]
+S_{sec}[\chi_A]
}
\]

with no second curvature term.

Perform the `3+1` split while retaining `(varpi_-,B)` until the primary constraints are identified.

Then eliminate the regular compatibility pair and calculate the reduced two-form on

\[
(z;X,P;\text{section auxiliaries}).
\]

The decisive question is whether its new multiplier-dependent block is degenerate exactly along the already-existing embedding gauge directions, so that

\[
\boxed{(J_A,\chi_A)}
\]

still removes the entire section sector.

A surviving horizontal symplectic pair would be a genuine no-go for this minimal manifest-local route.

---

## 15. Status ledger for this pass

### `PROVED_HERE`

1. The four-form `B_I wedge T_-^I` gives a local Lorentz-covariant compatibility auxiliary for a composite minus coframe.
2. `delta_B S=0` imposes `T_-=0` and uniquely fixes `varpi_-=omega[e_-]` for an invertible coframe.
3. The pointwise map `B_I -> e_J wedge B_I-e_I wedge B_J` is injective; an explicit contraction proof gives `B_I=0` in its kernel.
4. Since domain and codomain both have 24 components, that map is an isomorphism.
5. Without other `varpi_-` couplings, the unique compatibility solution is `(varpi_-,B)=(omega[e_-],0)`.
6. With any additional algebraic `varpi_-` coupling, `B=-L_e^{-1}J` remains uniquely determined and `varpi_-=omega[e_-]` remains unique.
7. The compatibility connection therefore carries no independent homogeneous/Cauchy data and no second TT graviton.
8. The source-foliated mean curvature can be represented algebraically in the spatial auxiliary connection before compatibility elimination.
9. Eliminating the compatibility pair can shift the symplectic potential of existing composite/readout variables through `B wedge de_-`; uniqueness of the connection sector alone does not settle that remaining rank.

### `KNOWN_THEOREM`

1. An invertible coframe has a unique torsion-free metric-compatible Lorentz spin connection.
2. The internal normal built from the spatial coframe and the tetrad expression `K=E^{aI}D_an_I` reproduce the geometric mean extrinsic curvature on the torsion-free shell.

### `REFUTED`

1. Any auxiliary compatible minus connection necessarily reintroduces a second Palatini/Holst spin-2 kinetic sector.
2. The previous derivative-free algebraic-connection no-go implies that no zero-DOF local first-order compatibility realization can exist.

### `CONJECTURE`

1. After combining the compatibility pair with the already-existing embedding first-class constraints and York/CMC gauge section, the induced velocity terms are entirely vertical and the total physical DOF count remains unchanged.

### `OPEN`

1. Full combined `3+1` presymplectic/Dirac matrix after compatibility elimination.
2. Whether all induced multiplier-dependent velocity terms lie in the embedding/parent gauge ideal.
3. Boundary/degenerate-coframe patches where the pointwise compatibility map or FP operator can lose rank.
4. All-order manifest source--target Cartan/Holst action.
