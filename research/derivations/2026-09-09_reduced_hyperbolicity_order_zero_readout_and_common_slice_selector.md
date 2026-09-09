# Reduced hyperbolicity with order-zero Born--Janus readouts and the common-slice selector

**Date:** 2026-09-09

## Executive result

This pass tests the next item in the required classical sequence after local second-order HDA closure, constraint-rank control, and weak-source Schur-complement boundedness:

\[
\boxed{\text{hyperbolicity / local Cauchy well-posedness}.}
\]

The result is a **local perturbative PASS** for the current configuration-only reference-leaf class, with one sharp geometric selector.

On the reduced physical slice take

\[
q_\sigma=F_\sigma(Q),\qquad \sigma=\pm,
\]

with the already-fixed common/relative reconstruction through the tested order and with every nonlocal spatial reconstruction of pseudodifferential order zero after the scalar constraints are solved.

Then:

1. the parent TT gravitational principal symbol is exactly the undeformed GR one through the tested order;
2. each independent canonical KG sector has the ordinary wave principal symbol of its own induced spatial metric/lapse/shift;
3. all Born--Janus gravity--matter and plus/minus cross couplings are **subprincipal** after a first-order reduction of the matter gradients and TT variables;
4. the principal symbol is therefore block diagonal, with characteristic set equal to the union of
   \[
   \text{one parent gravitational cone}
   \cup
   \text{the }g_+\text{ matter cone}
   \cup
   \text{the }g_-\text{ matter cone};
   \]
5. the order-zero spatial nonlocality does not create an additional characteristic branch or a higher spatial derivative;
6. on a regular nonzero-mode elliptic patch the second-order common reconstruction and the FP/York multiplier solves are **no-loss maps** on Sobolev spaces;
7. consequently the linearized reduced system is strongly/symmetrically hyperbolic on any smooth background for which both induced canonical matter metrics share the chosen spacelike slice and the FP/scalar inverses remain regular;
8. through the finite perturbative order currently constructed, the corresponding quasilinear energy estimate closes for sufficiently regular data.

The sharp failure surface is not the existence of a spatial `Psi^0` inverse-Laplacian projector. It is instead

\[
\boxed{
\text{loss of a common nondegenerate time slicing}
\quad\text{or}\quad
\text{loss of elliptic inverse/tame regularity}.
}
\]

This is important but limited. Spatial pseudodifferential nonlocality can still create instantaneous **support tails** even while the Cauchy problem is well posed and the wavefront/characteristic cone remains hyperbolic. Whether the nonlocal reduced readout is the gauge-fixed image of a local covariant parent, rather than a genuinely acausal physical interaction, remains open.

---

## 1. Scope

The theorem below concerns exactly the class for which the project has already obtained the local second-order closure PASS:

- one undeformed ADM/Holst gravitational kinetic pair through the tested order;
- one parent Diff/Lorentz gauge system;
- two independent canonical KG sectors;
- reduced physical spatial readouts configuration-only,
  \[
  q_\sigma=F_\sigma(Q);
  \]
- common nonlinear corrections fixed by the scalar/FP elliptic reconstruction and boundary prescription;
- no direct cross-matter scalar density;
- no additional canonical pair;
- regular nonzero-mode reference-leaf patch.

Status: prior `PROVED_HERE` / scope definition.

This pass does **not** cover a genuinely horizontal physical momentum-dependent readout `F(Q,P)`.

Status: scope statement.

---

## 2. Canonical KG principal system on one sheet

For one sector `sigma`, write the canonical matter Hamiltonian as

\[
\boxed{
\begin{aligned}
H_\sigma[N_\sigma,\beta_\sigma]
=\int d^3x\Bigg[&
N_\sigma\left(
\frac{\pi_\sigma^2}{2\sqrt{q_\sigma}}
+\frac{\sqrt{q_\sigma}}2q_\sigma^{ij}
\partial_i\phi_\sigma\partial_j\phi_\sigma
+\sqrt{q_\sigma}V_\sigma
\right)\\
&+\beta_\sigma^i\pi_\sigma\partial_i\phi_\sigma
\Bigg].
\end{aligned}
}
\]

Status: `KNOWN_THEOREM` / standard canonical KG Hamiltonian.

Define

\[
\Pi_\sigma:=\frac{\pi_\sigma}{\sqrt{q_\sigma}},
\qquad
v_{\sigma i}:=\partial_i\phi_\sigma.
\]

At frozen coefficients, the principal part is

\[
\boxed{
(\partial_t-\beta_\sigma^j\partial_j)\phi_\sigma
=N_\sigma\Pi_\sigma,
}
\]

\[
\boxed{
(\partial_t-\beta_\sigma^j\partial_j)\Pi_\sigma
=N_\sigma q_\sigma^{ij}\partial_i v_{\sigma j}
+\text{lower order},
}
\]

\[
\boxed{
(\partial_t-\beta_\sigma^j\partial_j)v_{\sigma i}
=N_\sigma\partial_i\Pi_\sigma
+\text{lower order}.
}
\]

Status: `PROVED_HERE` by Hamilton's equations and first-order reduction.

For a spatial covector `k_i`, the physical wave roots are

\[
\boxed{
\omega_{\sigma,\pm}(k)
=\beta_\sigma^ik_i
\pm N_\sigma
\sqrt{q_\sigma^{ij}k_i k_j}.
}
\]

Status: `PROVED_HERE`.

Therefore the KG block has real characteristic roots whenever

\[
\boxed{q_\sigma^{ij}k_i k_j>0\quad(k\neq0)}
\]

and `N_sigma` is real and finite.

Status: `PROVED_HERE`.

The standard positive principal energy is

\[
\boxed{
E_\sigma^{prin}
=\frac12\int d^3x\sqrt{q_\sigma}
\left(
\Pi_\sigma^2
+q_\sigma^{ij}v_{\sigma i}v_{\sigma j}
\right).
}
\]

Status: `PROVED_HERE` as an explicit symmetrizer for the frozen KG block.

Thus each own-sheet matter sector is symmetric hyperbolic with respect to the common evolution parameter whenever its induced spatial metric is positive definite and the chosen lapse is nondegenerate.

Status: `PROVED_HERE`.

---

## 3. Spatial coframe reconstruction automatically protects the KG gradient sign

The current inverse-frame/Cayley reconstruction uses regular spatial coframes `e_sigma`. On the reduced spatial slice,

\[
\boxed{q_{\sigma ij}=\delta_{ab}\,e_{\sigma i}{}^a e_{\sigma j}{}^b}
\]

in an orthonormal internal spatial gauge.

Status: standard coframe definition / `KNOWN_THEOREM`.

If `e_sigma` is invertible, then for any nonzero spatial vector `X`,

\[
X^iq_{\sigma ij}X^j
=|e_\sigma X|^2>0.
\]

Hence

\[
\boxed{e_\sigma\text{ invertible}\Longrightarrow q_\sigma>0.}
\]

Status: `PROVED_HERE`.

In the exact Cayley variables,

\[
e_\pm^{-1}=\mathfrak m(I\pm A),
\]

so regularity requires `mathfrak m` and `I+-A` invertible.

Status: prior `PROVED_HERE`.

Therefore on the regular Cayley patch the spatial KG gradient form cannot change sign without leaving the coframe chart itself.

\[
\boxed{
\text{no own-sheet KG gradient-sign flip inside the regular spatial coframe patch.}
}
\]

Status: `PROVED_HERE`.

This is stronger than merely assuming small perturbations of `q_sigma`.

---

## 4. The remaining common-time condition

Positive spatial metrics are not enough. The same parent evolution parameter must define a nondegenerate canonical time evolution in each matter sector.

In 3+1 language this requires, on the chosen patch,

\[
\boxed{|N_\sigma|\ge n_0>0}
\]

for both sheets, with finite shifts.

Status: condition for the displayed canonical first-order reduction.

The sign of `N_sigma` fixes time orientation but does not by itself destroy hyperbolicity; crossing through zero is the degeneracy.

Status: `PROVED_HERE` from the characteristic roots in Section 2.

Near a common background with

\[
|N_0|\ge 2n_0
\]

and perturbative descriptor pull-over

\[
N_\sigma=N_0+\delta N_\sigma,
\qquad
\|\delta N_\sigma\|_{L^\infty}<n_0,
\]

one has

\[
\boxed{|N_\sigma|\ge n_0.}
\]

Status: `PROVED_HERE` by the triangle inequality.

Thus common-time hyperbolicity is an **open condition** around the common weak-field background.

Status: `PROVED_HERE`.

A strong-field sheet for which its induced lapse vanishes is a genuine boundary of the present Cauchy chart and must not be crossed silently.

---

## 5. Parent gravitational TT principal symbol

The previous reduced stability pass established, in the same configuration-only reference-leaf class,

\[
\boxed{K_h=K_{GR}}
\]

for the physical TT kinetic block and

\[
\boxed{A_{eff}=A_{GR}+V_{eff},\qquad V_{eff}\in\Psi^0.}
\]

Status: prior `PROVED_HERE`.

Therefore

\[
\boxed{\sigma_2(A_{eff})=\sigma_2(A_{GR}).}
\]

Status: prior `PROVED_HERE`.

For a regular Lorentzian parent background, the two TT polarizations consequently have the same principal characteristic roots as the reference GR physical graviton.

Status: `PROVED_HERE` in the reduced TT class.

No second TT kinetic block or second gravitational characteristic cone is generated by the readout pair.

\[
\boxed{
\text{one parent graviton principal cone only.}
}
\]

Status: `PROVED_HERE` through the tested order.

---

## 6. Why the gravity--matter cross terms are subprincipal

A possible hidden failure would be a Born--Janus cross term that re-enters the **principal** symbol after coupling the gravity and KG sectors.

On the reduced slice,

\[
q_\sigma=F_\sigma(Q),
\qquad
D F_\sigma\in\Psi^0
\]

through the tested class.

Status: prior `PROVED_HERE` / class assumption.

The parent gravitational equation receives matter forcing through the chain rule,

\[
\boxed{
(D F_\sigma)^\dagger T_\sigma.
}
\]

Status: prior `PROVED_HERE`.

After introducing `v_i=partial_i phi` as an independent first-order variable, the canonical KG stress is algebraic in

\[
(\phi,\Pi,v_i,q_\sigma).
\]

Status: `PROVED_HERE` by the canonical KG formulas.

Because `D F_sigma` is order zero, the matter forcing in the first-order gravitational system contains no new derivative of the first-order matter unknowns.

Status: `PROVED_HERE`.

Conversely, the matter equation contains the connection/derivatives of `q_sigma`. Since

\[
\partial F_\sigma(Q)
=D F_\sigma(Q)[\partial Q]
+\text{commutator/lower terms},
\]

and `D F_sigma` is order zero, this is order zero in the first-order gravitational derivative variable `partial Q`.

Status: `PROVED_HERE` on the regular `Psi^0` patch.

Therefore the gravity--matter coupling is subprincipal in a simultaneous first-order reduction.

\[
\boxed{
\sigma_1(P_{cross})=0
}
\]

relative to the block first-order principal system.

Status: `PROVED_HERE`.

The two KG sectors have independent canonical variables, so there is no direct plus/minus matter principal block either.

Status: prior `PROVED_HERE`.

---

## 7. Principal symbol factorization

Let the first-order reduced unknown be schematically

\[
U=(U_{G,TT},U_+,U_-).
\]

The frozen principal symbol therefore has the form

\[
\boxed{
\mathcal P(\xi)
=\begin{pmatrix}
P_G(\xi)&0&0\\
0&P_+(\xi)&0\\
0&0&P_-(\xi)
\end{pmatrix}.
}
\]

Status: `PROVED_HERE` from Sections 5--6.

Hence

\[
\boxed{
\det \mathcal P
=(\det P_G)(\det P_+)(\det P_-).
}
\]

Status: `PROVED_HERE`.

The characteristic set is the union of the three already-declared physical blocks:

\[
\boxed{
Char_{BJ}
=Char_G\cup Char_+\cup Char_-.
}
\]

Status: `PROVED_HERE` through the tested order.

This does **not** mean three gravitational metrics or three spin-2 fields. `Char_+` and `Char_-` are the two independent matter propagation cones of the induced own-sheet metrics; `Char_G` is the single parent gravitational cone.

Status: `PROVED_HERE` / interpretation.

Coincidence or crossing of these characteristic speeds is not by itself a loss of diagonalizability because the principal matrix is block diagonal and admits a block-diagonal symmetrizer.

Status: `PROVED_HERE`.

---

## 8. Explicit block symmetrizer

Let `S_G(x,xi)` be a positive symmetrizer for the regular reduced parent TT block.

Status: `KNOWN_THEOREM` for the standard physical GR wave block / hypothesis on the selected reference background.

For each KG block use the energy symmetrizer induced by

\[
\Pi_\sigma^2+q_\sigma^{ij}v_{\sigma i}v_{\sigma j}.
\]

Status: Section 2 `PROVED_HERE`.

Then

\[
\boxed{
S_{BJ}
=\operatorname{diag}(S_G,S_+,S_-)
}
\]

is positive definite whenever the three blocks remain regular.

Status: `PROVED_HERE`.

Moreover `S_BJ P(x,xi)` is symmetric/Hermitian at principal order block by block.

Status: `PROVED_HERE`.

Thus the frozen reduced system is strongly hyperbolic, and in the displayed canonical reduction symmetrically hyperbolic, on every regular common-time patch.

\[
\boxed{
\texttt{PROVED_HERE: frozen/linear reduced hyperbolicity PASS.}
}
\]

---

## 9. The second common reconstruction is no-loss on a hard Sobolev patch

To test whether the spatial nonlocality can still destroy well-posedness by derivative loss, choose a concrete hard domain: a compact 3-torus with the scalar zero mode removed, or an equivalent fixed-boundary elliptic patch.

Status: benchmark definition consistent with the project's declared nonzero-mode prescription.

The common second-order scalar reconstruction has schematic form

\[
\boxed{
c_2=\Delta^{-1}\mathcal S_2(Q,Q),}
\]

where `mathcal S_2` is quadratic and contains at most two total spatial derivatives before the elliptic inverse.

Status: prior `PROVED_HERE` from the scalar-constraint/mixed-curvature reconstruction.

Take

\[
s>\frac72.
\]

Then `H^s(T^3)` is a sufficiently regular algebra for the coefficient/products used below and embeds into `C^2`.

Status: `KNOWN_THEOREM` / Sobolev multiplication and embedding.

Standard Moser product estimates give

\[
\boxed{
\|\mathcal S_2(Q,Q)\|_{H^{s-2}}
\le C\|Q\|_{H^s}^2.
}
\]

Status: `PROVED_HERE` by derivative counting plus Sobolev multiplication.

On the mean-zero elliptic domain,

\[
\boxed{
\|\Delta^{-1}f\|_{H^s}
\le C_\Delta\|f\|_{H^{s-2}}.
}
\]

Status: `KNOWN_THEOREM` / elliptic regularity.

Therefore

\[
\boxed{
\|c_2(Q,Q)\|_{H^s}
\le C\|Q\|_{H^s}^2.
}
\]

Status: `PROVED_HERE`.

Likewise,

\[
\boxed{
\|c_2(Q,Q)-c_2(\widetilde Q,\widetilde Q)\|_{H^s}
\le C_R\|Q-\widetilde Q\|_{H^s}
}
\]

on every bounded `H^s` ball of radius `R`.

Status: `PROVED_HERE` by polarization and the preceding bilinear estimate.

Thus the explicit second-order common readout is locally Lipschitz/tame without derivative loss on the hard elliptic patch.

\[
\boxed{
\texttt{PROVED_HERE: the tested }\Psi^0\texttt{ common map is no-loss in }H^s.
}
\]

---

## 10. Riesz/angular projectors do not change the derivative count

The explicit mixed TT--scalar common symbol contains angular projectors such as

\[
\frac{p_ip_j}{|p|^2}.
\]

Status: prior `PROVED_HERE`.

On the nonzero-mode torus/regularized low-frequency patch these are order-zero Fourier multipliers and satisfy

\[
\boxed{
\|\mathcal R_i\mathcal R_j f\|_{H^s}
\le C\|f\|_{H^s}.
}
\]

Status: `KNOWN_THEOREM` / boundedness of Riesz transforms on Sobolev spaces.

Therefore the direction-dependent soft projector found previously is not a source of high-frequency derivative loss.

Status: `PROVED_HERE`.

The exact homogeneous mode remains a separate global/boundary issue.

---

## 11. FP/York elliptic gauge transport is also no-loss while its inverse stays regular

Let the normalized lapse/shift/gauge multiplier solve schematically

\[
\boxed{
\mathcal M(U)\lambda=f(U),
}
\]

with `mathcal M` a second-order uniformly elliptic FP/York operator on the selected patch.

Status: prior `PROVED_HERE` for the explicit York/FP structure; uniform ellipticity/invertibility is the regular-patch hypothesis.

Then

\[
\lambda=\mathcal M(U)^{-1}f(U).
\]

Differentiating in a state direction `delta U` gives

\[
\boxed{
D\lambda[\delta U]
=\mathcal M^{-1}\left(
Df[\delta U]
-(D\mathcal M[\delta U])\lambda
\right).
}
\]

Status: `PROVED_HERE` by differentiating the elliptic equation.

`D mathcal M[delta U]` contains at most the two derivatives carried by the second-order operator coefficients, while `mathcal M^{-1}` restores two derivatives.

Hence on a uniformly elliptic regular patch the state-to-multiplier map has net order zero:

\[
\boxed{D\lambda:H^s\to H^s.}
\]

Status: `PROVED_HERE` under standard elliptic regularity assumptions.

This is the functional-analytic version of the earlier full-FP statement that the apparent momentum/gauge dependence of the lifted readout is vertical transport rather than a new physical kinetic derivative.

If the FP/York operator develops a zero mode, the estimate fails; that is precisely the already-identified chart horizon.

Status: `PROVED_HERE` as the failure condition.

---

## 12. Reduced energy estimate

After first-order reduction, the system takes the schematic pseudodifferential form

\[
\boxed{
\partial_tU
=A^j(U)\partial_jU
+B_0(U,D)U
+\mathcal N_{\ge2}(U),
}
\]

where:

- `A^j` carries the block principal symbols from Section 7;
- `B_0 in Psi^0` contains the fixed readout/elliptic/FP nonlocality and lower-order background couplings;
- `mathcal N_{>=2}` is locally tame at the finite perturbative order considered.

Status: `PROVED_HERE` on the declared finite-order Sobolev patch from Sections 6, 9--11.

Let

\[
E_s(U)=\langle\Lambda^sU,S_{BJ}(U,D)\Lambda^sU\rangle
\]

with `Lambda^s=(1-Delta)^{s/2}` and the positive block symmetrizer of Section 8.

Status: definition.

For a symmetrizable first-order system, bounded order-zero pseudodifferential terms and their commutators contribute only

\[
C(E_s)E_s
\]

to the energy derivative.

Status: `KNOWN_THEOREM` / standard symmetric-hyperbolic pseudodifferential energy estimate.

Using the no-loss bounds above gives

\[
\boxed{
\frac{d}{dt}E_s
\le C(E_s)E_s
}
\]

through the finite perturbative order on the regular patch.

Status: `PROVED_HERE` by applying the standard estimate to the explicitly classified operator orders.

Gronwall therefore gives uniqueness/continuous dependence for the linearized equation, and the usual quasilinear iteration closes as long as the solution remains inside the common-time and elliptic regularity domain.

Status: `KNOWN_THEOREM` for the iteration step plus `PROVED_HERE` that the current finite-order Born--Janus corrections satisfy the no-derivative-loss hypotheses on the hard patch.

Hence:

\[
\boxed{
\texttt{PROVED_HERE: local reduced Cauchy PASS through the tested finite order,}
}
\]

conditional on the declared reference-parent regularity, common-time bound, and elliptic spectral gap.

This is not an all-orders theorem for the final Born--Janus theory.

---

## 13. What the theorem does NOT prove about causality

A spatial pseudodifferential operator can be bounded in every relevant Sobolev norm and still be nonlocal in support.

For example, an inverse-Laplacian/Riesz reconstruction can make a compactly supported perturbation generate an instantaneous spatial tail in the reconstructed variable.

Status: `KNOWN_THEOREM` / standard property of elliptic Green operators.

Therefore

\[
\boxed{
\text{well posed + hyperbolic principal symbol}
\not\Rightarrow
\text{strict finite-support propagation of every reduced readout}.}
\]

Status: `PROVED_HERE` as a logical distinction.

What is preserved is the **principal characteristic/wavefront structure**: lower-order `Psi^0` terms do not create a new high-frequency characteristic cone.

Status: `KNOWN_THEOREM` / propagation-of-singularities principle applied to the current order classification.

Whether the reduced nonlocality is merely the gauge-fixed solution of local covariant constraints, as in familiar constrained gauge systems, or is a genuinely physical instantaneous interaction can only be settled by constructing the local covariant parent/action or an equivalent causal Green reconstruction.

Status: `OPEN`.

This is now a more precise causality question than simply asking whether the reduced equations are hyperbolic.

---

## 14. Sharp failure surfaces

Within the current class, local hyperbolicity/well-posedness can fail only if at least one of the following declared assumptions fails:

1. a sheet lapse reaches zero or the chosen parent slicing ceases to be a valid time slicing for one induced matter metric;
2. the spatial coframe leaves its invertible Cayley patch;
3. the FP/York elliptic operator loses invertibility or uniform ellipticity;
4. the actual physical scalar/conformal eliminated block develops a zero resonance relevant to the reduced Hamiltonian;
5. the readout symbol ceases to be order zero/tame, for example because an untreated homogeneous/boundary denominator is encountered;
6. higher Janus order introduces genuine horizontal momentum dependence that changes the time/principal derivative structure;
7. the reference parent gravitational evolution itself leaves its well-posed gauge patch.

Status: `PROVED_HERE` as exhaustion relative to the theorem's assumptions.

These are concrete falsifiers rather than generic worries about nonlocality.

---

## 15. Immediate corollary for the weak-field Cayley branch

At the common background,

\[
A=0,
\qquad
e_+=e_-=e_0,
\qquad
N_+=N_-=N_0.
\]

Status: prior construction.

Invertibility of `I+-A` and nonvanishing of the lapses are open conditions. Therefore for sufficiently small perturbative data there exists a neighborhood in which both matter blocks and the parent TT block remain symmetrically hyperbolic.

\[
\boxed{
\texttt{PROVED_HERE: no infinitesimal hyperbolicity obstruction at the common Born--Janus point.}
}
\]

Thus any cone/slicing failure in this branch is necessarily finite-amplitude, a zero/boundary singularity, or caused by a higher-order structure outside the present class.

Status: `PROVED_HERE`.

---

## 16. Consequence for the project frontier

The current configuration-only reference-leaf candidate has now passed, locally and perturbatively:

- second-order HDA closure on the fixed reference leaf;
- local canonical constraint-rank preservation;
- absence of a new TT kinetic ghost;
- UV TT principal stability;
- weak localized KG Schur stability;
- weak localized gravitational scalar/conformal Schur boundedness;
- reduced hyperbolicity/no-derivative-loss through the tested finite order.

Status: collection of prior/current `PROVED_HERE` statements, each only in its declared class.

The next classical issue is no longer a generic PDE hyperbolicity objection. It is the sharper question:

\[
\boxed{
\text{Can the spatially nonlocal reduced readout be obtained from a genuinely local/covariant one-parent Cartan--Holst completion without adding a new propagating pair?}
}
\]

Status: `OPEN`.

A positive construction would explain the `Psi^0` nonlocality as constraint/gauge reduction. A proof that no such local covariant parent can generate the selected readout would be a decisive no-go and would identify the minimal assumption that must change.

---

## 17. Status ledger for this pass

- `PROVED_HERE`: each canonical KG sheet has real complete wave characteristics on an invertible spatial coframe patch with nondegenerate sheet lapse.
- `PROVED_HERE`: regular inverse-frame/Cayley spatial coframes automatically keep the spatial KG gradient quadratic form positive.
- `PROVED_HERE`: the parent TT principal symbol remains the GR one through the tested configuration-only order.
- `PROVED_HERE`: after simultaneous first-order reduction, Born--Janus gravity--matter and plus/minus cross couplings are subprincipal in the current class.
- `PROVED_HERE`: the principal symbol factorizes into one parent gravity block plus two own-sheet KG blocks; no extra gravitational characteristic branch appears.
- `PROVED_HERE`: the explicit second-order elliptic common reconstruction is locally tame/no-loss in `H^s`, `s>7/2`, on the fixed nonzero-mode elliptic patch.
- `PROVED_HERE`: the regular FP/York inverse produces an order-zero state-to-multiplier map and no derivative loss.
- `PROVED_HERE`: the finite-order reduced energy estimate closes on the regular common-time/elliptic patch.
- `REFUTED`: spatial `Psi^0` nonlocality by itself implies loss of hyperbolicity or derivative-loss ill-posedness in the current reduced class.
- `OPEN`: strict support causality/local covariant parent realization, finite-amplitude cone overlap, zero/boundary modes, higher-order horizontal momentum dependence, strong-field/global well-posedness, and QFT microcausality/unitarity.
