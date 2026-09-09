# Constraint-current clock trivialization and relative-Diff compensator no-go

**Date:** 2026-09-09

## Executive result

The previous pass asked for a local Cartan 3-form `K_3` whose spatial pullback would generate the zero-DOF clock/Stueckelberg constraint

\[
J_T=P_T-K_T\approx0.
\]

This note shows that the clock part is **less mysterious than it looked** and that the real obstruction lies elsewhere.

If the observer/section transport is genuinely only an existing parent Diff/Lorentz gauge transformation, then its canonical generator necessarily belongs to the parent first-class constraint ideal:

\[
\boxed{K_T=\kappa^A(T,z)\,C_A(z)}.
\]

For such a `K_T`, the extended canonical action

\[
S_{ext}=\int dt\left[
\Theta(z)\dot z+P_T\dot T-N^A C_A-u(P_T-\kappa^A C_A)
\right]
\]

is exactly rewritten by

\[
\widetilde N^A=N^A-u\kappa^A
\]

as

\[
\boxed{
S_{ext}=\int dt\left[
\Theta(z)\dot z+P_T(\dot T-u)-\widetilde N^A C_A
\right].
}
\]

Therefore `J_T` is a **trivial first-class extension** of the already existing parent gauge system: it adds zero physical DOF, but it also adds no new physical covariantizing mechanism.  The clock coupling can be absorbed into the existing lapse/shift/Lorentz multipliers.

This corrects the previous frontier:

\[
\boxed{
\text{we do not need to invent a new physical bulk current }K_3;
\text{ its admissible part is the existing constraint current.}
}
\]

In the first-order Cartan/Holst sector this current has a standard covariant representative.  Let

\[
B_{IJ}:=\frac1{2\kappa}
\left[\star(e_I\wedge e_J)+\frac1\gamma e_I\wedge e_J\right],
\qquad
L_H=B_{IJ}\wedge F^{IJ}+L_\Lambda.
\]

For a diffeomorphism `xi` and Lorentz parameter `lambda`, define

\[
\alpha^{IJ}:=i_\xi\omega^{IJ}-\lambda^{IJ}.
\]

Using

\[
\delta_{\xi,\lambda}\omega^{IJ}
=i_\xi F^{IJ}+D\alpha^{IJ},
\qquad
\Theta_H=B_{IJ}\wedge\delta\omega^{IJ},
\]

one obtains

\[
\boxed{
J^H_{\xi,\lambda}
=C^H_{\xi,\lambda}+dQ^H_{\xi,\lambda},
}
\]

with

\[
\boxed{
Q^H_{\xi,\lambda}=B_{IJ}\,\alpha^{IJ}
}
\]

and, in the declared convention,

\[
\boxed{
C^H_{\xi,\lambda}
=-i_\xi B_{IJ}\wedge F^{IJ}
-\alpha^{IJ}DB_{IJ}
-i_\xi L_\Lambda.
}
\]

The spatial pullback of `C^H` is the bulk canonical Diff/Lorentz constraint density, while `Q^H` is the boundary/superpotential term.  This is the first-order Holst version of the standard Iyer--Wald decomposition `J=C+dQ`.

Hence the acceptable Stueckelberg current is not a new interaction: it is the existing parent constraint current, possibly plus the fixed boundary representative.

However a second test reveals why this does **not** yet solve the Born--Janus localizer.

At linear order, the local compensator realization of the Janus reflection is

\[
\boxed{
h_+=h,
\qquad
h_-=-h+2Ry,
}
\]

with diagonal parent gauge

\[
\delta h=R\epsilon,
\qquad
\delta y=\epsilon.
\]

This gives correctly

\[
\delta h_-=R\epsilon.
\]

But if `y` is otherwise unconstrained, the minimally coupled minus matter sector has another independent symmetry:

\[
\delta h=0,
\qquad
\delta y=\zeta,
\qquad
\delta h_-=2R\zeta,
\]

with the corresponding minus-matter diffeomorphism.  Together with the diagonal transformation, these generate arbitrary independent linearized transformations of `h_+` and `h_-`.

Thus

\[
\boxed{
\texttt{REFUTED: a free pure-gauge compensator }y\texttt{ gives the desired local readout while preserving only one parent Diff.}
}
\]

It recreates a linear `Diff_+ x Diff_-` redundancy.

Therefore the compensator must be **section-fixed relative to the parent field**.  The minimal diagonal-invariant combination is

\[
q_H:=h-Ry,
\]

and imposing a condition

\[
\chi(q_H)=0
\]

gives

\[
\mathcal M y=D\chi\,h,
\qquad
\mathcal M=D\chi\,R.
\]

This is precisely the elliptic FP localizer already found.

The final no-go in this note is that, around Minkowski, no nontrivial regular finite-order **Lorentz-covariant** section-fixing operator built only from `eta` and derivatives can be simultaneously spatially elliptic and free of normal derivatives.  Its vector principal symbol has the Lorentz-covariant form

\[
\boxed{
\mathcal M_\mu{}^\nu(k)
=a(k^2)\delta_\mu{}^\nu+b(k^2)k_\mu k^\nu
}
\]

(up to parity-odd structures requiring additional tensors).  If it is nonzero at second or higher derivative order, it contains powers of `k_0` and therefore normal/time derivatives.  If all normal-derivative coefficients are removed without an additional timelike structure, Lorentz covariance removes the corresponding spatial principal part as well.

Hence

\[
\boxed{
\texttt{REFUTED: a regular finite-jet Lorentz-covariant metric-only section fixer can produce the needed purely spatial elliptic FP operator without extra normal/embedding structure.}
}
\]

This gives a sharper three-way picture:

1. **bare clock projector** `n(T)` -> foliation equation / wrong zero-DOF structure (`REFUTED` previously);
2. **unconstrained compensator** `y` -> accidental relative Diff / effectively `Diff_+ x Diff_-` (`REFUTED` here);
3. **section-fixed compensator** -> correct one-Diff and zero-DOF localizer, but the spatial elliptic section fixing needs a normal/embedding structure.

The important correction is that the clock current itself is not the new physical ingredient.  Its admissible Stueckelberg part is canonically trivial and is represented covariantly by the ordinary parent Noether/constraint current.  The remaining hard problem is:

\[
\boxed{
\text{construct a local Diff/Lorentz-covariant zero-DOF section-fixing auxiliary sector}
}
\]

whose `3+1` gauge-fixed form gives the already-proved elliptic second-class pair without introducing a preferred physical frame, a second Diff, or new homogeneous modes.

---

## 1. Canonical theorem: Stueckelberg transport inside the constraint ideal is trivial

Let the parent system have first-class constraints

\[
C_A(z)\approx0.
\]

Suppose the observer/section change is generated by the existing parent gauge orbit.  Then locally its Hamiltonian generator has the form

\[
\boxed{K_T=\kappa^A(T,z)C_A(z).}
\]

Status: `PROVED_HERE` from the definition of section transport as a parent gauge transformation.

Extend phase space by `(T,P_T)` and define

\[
\boxed{J_T=P_T-K_T.}
\]

Status: previous `PROVED_HERE` as the Stueckelberg constraint.

The canonical action is

\[
S_{ext}
=\int dt\left[
\Theta(z)\dot z+P_T\dot T
-N^A C_A
-u(P_T-\kappa^A C_A)
\right].
\]

Expand the last term:

\[
S_{ext}
=\int dt\left[
\Theta(z)\dot z+P_T(\dot T-u)
-(N^A-u\kappa^A)C_A
\right].
\]

Define the algebraically invertible multiplier change

\[
\boxed{\widetilde N^A=N^A-u\kappa^A.}
\]

Then

\[
\boxed{
S_{ext}
=\int dt\left[
\Theta(z)\dot z+P_T(\dot T-u)-\widetilde N^A C_A
\right].
}
\]

Status: `PROVED_HERE` exactly, including field-dependent `kappa^A`, because `N^A,u` are independent multipliers.

Variation in `u` now gives

\[
P_T\approx0,
\]

and variation in `P_T` gives

\[
\dot T=u.
\]

Thus the `(T,P_T)` sector is a trivial gauge pair decoupled from the physical parent after multiplier redefinition.

\[
\boxed{\Delta N_{phys}=0.}
\]

Status: `PROVED_HERE`.

This is stronger than the previous DOF count: it gives an explicit canonical equivalence.

---

## 2. Consequence for the meaning of `K_3`

The previous pass searched for a local covariant 3-form whose pullback equals `K_T`.

But if `K_T` is an existing gauge generator, an admissible `K_3` must represent the same parent constraint current, not a new physical current.

Thus a non-constraint component of `K_3` would mean one of two things:

- a new independent gauge generator has been added; or
- the clock couples physically.

Either would leave the minimal one-parent route.

Therefore

\[
\boxed{
K_3\text{ must lie in the covariant parent constraint-current class, modulo }dQ.
}
\]

Status: `PROVED_HERE` as a necessary condition for the minimal route.

---

## 3. First-order Holst representative

Choose the convention

\[
\boxed{
B_{IJ}
=\frac1{2\kappa}
\left[\star(e_I\wedge e_J)+\frac1\gamma e_I\wedge e_J\right].
}
\]

Let

\[
\boxed{L_H=B_{IJ}\wedge F^{IJ}+L_\Lambda.}
\]

Status: standard Holst notation / `KNOWN_THEOREM` modulo conventional global factors and signs.

The symplectic-potential 3-form is

\[
\boxed{\Theta_H(\delta)=B_{IJ}\wedge\delta\omega^{IJ}.}
\]

Status: direct variation / `KNOWN_THEOREM`.

For combined infinitesimal diffeomorphism and Lorentz transformation,

\[
\delta_{\xi,\lambda}\omega^{IJ}
=\mathcal L_\xi\omega^{IJ}-D\lambda^{IJ}
=i_\xi F^{IJ}+D(i_\xi\omega^{IJ}-\lambda^{IJ}).
\]

Status: `KNOWN_THEOREM` / Cartan identity for a connection.

Define

\[
\alpha^{IJ}=i_\xi\omega^{IJ}-\lambda^{IJ}.
\]

The Noether current is

\[
J^H_{\xi,\lambda}
=\Theta_H(\delta_{\xi,\lambda})-i_\xi L_H.
\]

Substitute:

\[
\begin{aligned}
J^H_{\xi,\lambda}
={}&B_{IJ}\wedge i_\xi F^{IJ}
+B_{IJ}\wedge D\alpha^{IJ}\\
&-i_\xi(B_{IJ}\wedge F^{IJ})
-i_\xi L_\Lambda.
\end{aligned}
\]

Using

\[
i_\xi(B\wedge F)=i_\xi B\wedge F+B\wedge i_\xi F
\]

because `deg B=2`, and

\[
B_{IJ}\wedge D\alpha^{IJ}
=d(B_{IJ}\alpha^{IJ})-(DB_{IJ})\alpha^{IJ},
\]

one gets

\[
\boxed{
J^H_{\xi,\lambda}
=C^H_{\xi,\lambda}+dQ^H_{\xi,\lambda},
}
\]

with

\[
\boxed{Q^H_{\xi,\lambda}=B_{IJ}\alpha^{IJ},}
\]

and

\[
\boxed{
C^H_{\xi,\lambda}
=-i_\xi B_{IJ}\wedge F^{IJ}
-\alpha^{IJ}DB_{IJ}
-i_\xi L_\Lambda.
}
\]

Status: `PROVED_HERE` in the declared sign convention.

This is consistent with the standard covariant-phase-space decomposition of the diffeomorphism current into constraints plus a Noether potential.

Primary references:

- V. Iyer, R. M. Wald, *Some properties of the Noether charge and a proposal for dynamical black hole entropy*, Phys. Rev. D 50, 846 (1994).
- M. Montesinos, D. Gonzalez, R. Romero, M. Celada, *Off-shell Noether currents and potentials for first-order general relativity*, Symmetry 13, 348 (2021), arXiv:2011.02496.  The latter explicitly treats Palatini/Holst off-shell currents and potentials and confirms the first-order framework and Immirzi dependence.

Status of those source statements: `KNOWN_THEOREM`.

---

## 4. Canonical pullback

Let `iota_Sigma` be the embedding of a Cauchy slice.

Then the bulk gauge generator associated with `(xi,lambda)` is represented by

\[
\boxed{
K[\xi,\lambda]
=\int_\Sigma\iota_\Sigma^*C^H_{\xi,\lambda}
+K_{matter}+K_{aux}
}
\]

plus the fixed boundary generator determined by the chosen `Q` representative.

Status: `KNOWN_THEOREM` for the standard covariant/canonical constraint correspondence; `K_aux` remains conditional on a covariant auxiliary action.

The key Born--Janus point is that the observer section generator `K_T` is precisely such a field-dependent parent gauge generator.

Therefore the gravitational/matter part of the desired `K_3` already exists as the standard constraint current.

Status: `PROVED_HERE` locally for the already-covariant parent sectors.

---

## 5. Field-dependent descriptors do not change the conclusion

In the Born--Janus construction, the section descriptor may depend on the state,

\[
\xi=\xi_T[z],
\qquad
\lambda=\lambda_T[z].
\]

Then the Hamiltonian

\[
K_T=K[\xi_T[z],\lambda_T[z]]
\]

has additional functional derivatives from the state dependence of the descriptor.

Those terms are proportional to the parent constraints because the descriptor multiplies the constraint generator itself.

Status: `PROVED_HERE` by direct variation of `kappa^A(z)C_A(z)`.

They are exactly the terms already encoded by the full-FP/state-dependent anchor and the Maurer--Cartan observer connection.

Thus field dependence does not turn the Stueckelberg current into new physical content.

---

## 6. `dT wedge K_3` is a multiplier/canonical-coordinate effect

If one writes schematically

\[
L_T=dT\wedge K_3,
\]

with `K_3` the parent constraint current, the `3+1` normal component produces a term

\[
\dot T\,K_T.
\]

But the canonical theorem of Section 1 shows that this term is absorbed by a redefinition of the lapse/shift/Lorentz multipliers.

Therefore

\[
\boxed{
\texttt{REFUTED: }dT\wedge K_3\texttt{ must represent a new nontrivial bulk interaction in the minimal route.}
}
\]

It may instead be viewed as the symplectic/canonical imprint of a time-dependent gauge-coordinate change.

This is consistent with a covariant field-dependent diffeomorphism acting as a gauge transformation of the parent action.

---

## 7. Linear local compensator revisited

At a flat reference point, define the local linear readouts

\[
\boxed{h_+=h,}
\]

\[
\boxed{h_-=-h+2Ry.}
\]

Here

\[
(Ry)_{\mu\nu}=2\partial_{(\mu}y_{\nu)}
\]

up to the normalization convention for `R`.

Take the diagonal parent gauge transformation

\[
\boxed{\delta_\epsilon h=R\epsilon,}
\qquad
\boxed{\delta_\epsilon y=\epsilon.}
\]

Then

\[
\delta_\epsilon h_+
=R\epsilon,
\]

and

\[
\delta_\epsilon h_-
=-R\epsilon+2R\epsilon
=R\epsilon.
\]

Status: previous/current `PROVED_HERE`.

So the compensator solves the **local covariance** problem at the linear kinematic level.

---

## 8. Unconstrained compensator generates an accidental relative Diff

Suppose the action contains

\[
S_{FP}[h]
+S_m^+[\eta+h,\psi_+]
+S_m^-[\eta+h_-,\psi_-]
\]

and no term that fixes `y` relative to `h`.

Status: candidate class.

Now take

\[
\delta_\zeta h=0,
\qquad
\delta_\zeta y=\zeta.
\]

Then

\[
\boxed{\delta_\zeta h_-=2R\zeta.}
\]

The minus matter action is independently invariant under the corresponding linearized diffeomorphism if

\[
\delta_\zeta\psi_-=\mathcal L_{2\zeta}\psi_-.
\]

The gravitational and plus-matter sectors are unchanged.

Therefore the full candidate has an independent relative gauge transformation.

Status: `PROVED_HERE` at the linearized minimally-coupled level.

Together with the diagonal symmetry, define

\[
\xi_+=\epsilon,
\qquad
\xi_-=\epsilon+2\zeta.
\]

Since `epsilon,zeta` are arbitrary, `xi_+,xi_-` are arbitrary independently.

Hence the symmetry algebra contains the linearized product

\[
\boxed{\mathrm{Diff}_+\times\mathrm{Diff}_-.}
\]

Status: `PROVED_HERE` at the linear abelianized level.

Thus

\[
\boxed{
\texttt{REFUTED: an unconstrained pure compensator }y\texttt{ is an acceptable one-parent completion.}
}
\]

It reintroduces exactly the independent-sheet gauge redundancy the project is designed to avoid.

---

## 9. Why section fixing is necessary

The diagonal-invariant combination is

\[
\boxed{q_H=h-Ry.}
\]

Indeed

\[
\delta_\epsilon q_H=0.
\]

Status: `PROVED_HERE`.

A condition

\[
\boxed{\chi(q_H)=0}
\]

preserves the diagonal parent gauge but is not invariant under the relative shift `delta y=zeta`.

Thus it removes the accidental relative Diff.

Expanding,

\[
D\chi(h-Ry)=0,
\]

so

\[
\boxed{\mathcal M y=D\chi h,}
\qquad
\boxed{\mathcal M=D\chi R.}
\]

Status: `PROVED_HERE`.

This is exactly the FP localization equation already used in the canonical parent.

Therefore the elliptic section-fixing equation is not decorative: it is what prevents the local compensator from recreating two independent Diffs.

---

## 10. Lorentz-covariant section-fixing symbol no-go

We now ask whether `chi` can be a regular finite-order manifestly Lorentz-covariant operator built only from the flat metric and derivatives, while producing an **instantaneous spatial elliptic** operator for `y` with no normal derivatives.

Consider the principal symbol of the resulting vector operator `M` around Minkowski.

With only `eta_{mu nu}` and a covector `k_mu`, every parity-even Lorentz-covariant vector endomorphism has the form

\[
\boxed{
\mathcal M_\mu{}^\nu(k)
=a(k^2)\delta_\mu{}^\nu
+b(k^2)k_\mu k^\nu
}
\]

for polynomial `a,b` in a finite-jet theory.

Status: `PROVED_HERE` by Lorentz tensor classification with one covector and the metric.

A parity-odd term would require an additional independent vector/tensor to contract the Levi-Civita tensor; none exists in the metric-only class.

Status: `PROVED_HERE`.

If `a` or `b` contains a nonzero derivative-order term, then

\[
k^2=-k_0^2+|\mathbf k|^2
\]

and/or the explicit `k_mu k^nu` term contains powers of `k_0`.

Therefore the operator contains normal/time derivatives.

Status: `PROVED_HERE`.

To remove all `k_0` dependence while keeping Lorentz covariance for arbitrary `k`, the nonzero derivative principal coefficients must vanish.  But then there is no nontrivial spatial elliptic principal symbol left.

Thus

\[
\boxed{
\texttt{REFUTED: a regular finite-jet Lorentz-covariant metric-only section fixer can be both nontrivially spatial-elliptic and free of normal derivatives.}
}
\]

This is a linear principal-symbol no-go under the declared finite-jet/metric-only assumptions.

It is the section-fixing analogue of the earlier finite-jet readout projector no-go.

---

## 11. Why a covariant hyperbolic gauge condition is not enough

A manifestly Lorentz-covariant choice such as de Donder gauge gives an FP operator with principal part

\[
\Box\delta_\mu{}^\nu.
\]

Status: `KNOWN_THEOREM` at the linearized level.

That operator is hyperbolic rather than spatially elliptic.

If used as a fundamental equation for the compensator after relative Diff has been broken, it admits homogeneous time-dependent solutions unless additional gauge/constraint structure removes them.

Therefore simply replacing the spatial FP inverse by a covariant retarded/advanced `Box^{-1}` changes the Cauchy/DOF problem and does not reproduce the already-proved zero-DOF instantaneous localizer.

Status: `PROVED_HERE` as a DOF/scope distinction; the exact DOF count of any specific hyperbolic auxiliary model requires its own Dirac analysis.

---

## 12. Corrected three-branch classification

### Branch A — bare clock-normal localizer

Use `n(T)` directly in the localizer without compensated section transport.

Result: clock Euler--Lagrange equation is generically independent.

Status: previous `REFUTED`.

### Branch B — free compensator

Use `h_-=-h+2Ry` with unconstrained `y`.

Result: accidental relative Diff, giving linear `Diff_+ x Diff_-`.

Status: current `REFUTED`.

### Branch C — section-fixed compensator

Use the local compensator but impose

\[
\chi(h-Ry)=0.
\]

Result: one diagonal Diff and no independent relative gauge; after fixed spatial normal the FP equation is elliptic and the canonical second-class localization removes the auxiliary pair.

Status: previous/current `PROVED_HERE` on the regular spatial patch.

Remaining issue: make the section fixing manifestly covariant while keeping its normal/embedding structure pure gauge and zero-DOF.

Status: `OPEN`.

---

## 13. What happened to the clock `K_3` problem

The admissible observer Stueckelberg generator is a combination of existing constraints.

Therefore its covariant current is the ordinary parent constraint current.

In Holst language this is represented by `C^H_{xi,lambda}` above, plus matter/auxiliary contributions and the fixed boundary representative.

Consequently

\[
\boxed{
\texttt{PROVED_HERE: there is no independent bulk-current obstruction in the pure clock sector.}
}
\]

The unresolved part is the covariant **auxiliary section-fixing sector**, not the existence of a new gravitational clock current.

This demotes the previous request to construct an arbitrary new `K_3` as the P0 itself.

---

## 14. New P0

Construct or refute a local 4D auxiliary action

\[
\boxed{S_{sec}[e,\omega,y,\lambda,\ldots]}
\]

with an embedding/normal structure that is pure gauge, such that:

1. only the single parent Diff/Lorentz remains as physical gauge;
2. no independent relative `Diff_-` survives;
3. the section auxiliary fields carry zero propagating DOF;
4. in a regular gauge the Dirac pair reduces to
   \[
   p_y\approx0,
   \qquad
   \mathcal M_{spatial}y-D\chi h\approx0;
   \]
5. `M_spatial` has the already-tested elliptic/FP principal symbol;
6. the two readouts reproduce the gauge-even / physical-odd tangent;
7. after solving the section constraints, the same `Psi^0` reduced readout is recovered;
8. there is no new scalar clock/aether mode and no second spin-2 pair.

The sharp next falsifier is now:

\[
\boxed{
\text{prove that every local Diff/Lorentz-covariant zero-DOF section-fixing extension}
\text{ either leaves a relative Diff, introduces a preferred physical normal, or propagates extra modes.}
}
\]

A counterexample would be the desired 4D completion mechanism.

---

## 15. Status ledger for this pass

### `PROVED_HERE`

- If section transport is an existing parent gauge transformation, `K_T=kappa^A C_A` lies in the first-class constraint ideal.
- The extended clock action with `J_T=P_T-kappa^A C_A` is exactly equivalent by multiplier redefinition to the parent plus a trivial gauge pair `P_T=0`.
- In the declared Holst convention, `J^H_{xi,lambda}=C^H_{xi,lambda}+dQ^H_{xi,lambda}` with the displayed `C^H,Q^H`.
- State dependence of the descriptor adds only constraint-proportional terms.
- The local linear compensator makes both readouts transform with the same diagonal Diff.
- If unconstrained, the compensator also generates an independent relative minus Diff; diagonal + relative generate linear `Diff_+ x Diff_-`.
- Imposing `chi(h-Ry)=0` removes the relative gauge and gives the FP equation `M y=Dchi h`.
- A finite-jet Lorentz-covariant metric-only vector section-fixing symbol cannot be both nontrivially spatial elliptic and free of normal derivatives.

### `REFUTED`

- `dT wedge K_3` must be a new physical bulk interaction in the minimal route.
- A free pure-gauge compensator can localize the Janus readout while retaining only one parent Diff.
- A regular finite-jet Lorentz-covariant metric-only section fixer can produce the needed zero-DOF spatial elliptic operator without normal/embedding structure.

### `KNOWN_THEOREM`

- Iyer--Wald current decomposition into constraints plus Noether charge in diffeomorphism-covariant theories.
- First-order Palatini/Holst off-shell Noether-current/potential framework; see Montesinos et al., arXiv:2011.02496.
- Linearized de Donder FP principal operator is hyperbolic (`Box`).

### `OPEN`

- Explicit local 4D zero-DOF section-fixing sector with pure-gauge normal/embedding and no relative Diff.
- All-order/global implementation and boundary/zero modes.
