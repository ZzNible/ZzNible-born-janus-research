# Minisuperspace non-predictivity and first-gradient cone universality

**Date:** 2026-09-03

## Executive result

The previous pass proposed deriving the first nonlinear homogeneous Born-Janus source coefficient from closure after abandoning the exact historical radiation factor `V=b/a` as a fundamental identity.

This note shows that **FLRW closure cannot do that job**.

In a homogeneous reparametrization-invariant truncation there is only one scalar constraint. Its self-bracket vanishes identically, so an arbitrary nonlinear source coefficient remains first-class. Therefore no calculation confined to FLRW can determine that coefficient from “constraint closure”.

The first nontrivial closure information appears only after restoring spatial gradients. For two independent minimally coupled scalar matter sectors seeing configuration-only ADM readouts

\[
(N_\sigma,q_{\sigma ij})=(N\ell_\sigma,q_{\sigma ij}),
\]

with one common shift and one parent HDA, the matter principal bracket forces

\[
\boxed{
\ell_+^2 q_+^{ij}
=
\ell_-^2 q_-^{ij}
=
s^{ij},
}
\]

where `s^{ij}` is the single HDA structure metric.

Equivalently,

\[
\boxed{q_{\sigma ij}=\ell_\sigma^2 s_{ij}.}
\]

Thus both physical four-metrics are conformal to the same HDA metric in this class. In particular an odd physical TT tangent

\[
\delta q_-^{TT}=-\delta q_+^{TT}\neq0
\]

is impossible.

This provides a very low-order, principal-symbol version of the more elaborate mixed-stress/HDA obstruction already found at 2PM.

The surviving lesson is precise:

\[
\boxed{
\text{FLRW can benchmark the deck, but cannot determine the nonlinear source coefficient.}
}
\]

and

\[
\boxed{
\text{the coefficient is a genuinely }3+1\text{ HDA question.}
}
\]

But in the regular configuration-only local class, the first spatial-gradient HDA already forces cone universality/conformality and kills the desired odd TT readout. Any surviving completion must therefore leave that class — through momentum/history dependence, non-additive matter structure, matter-dependent readouts, singular constraints, or another explicit relaxation.

---

## 1. Homogeneous closure has no structure-function content

Consider a homogeneous reparametrization-invariant parent action

\[
\boxed{
S=\int dt\left(p_A\dot q^A+\pi_I\dot\psi^I-NC(q,p,\psi,\pi)\right).
}
\]

There is one scalar constraint

\[
\boxed{C\approx0.}
\]

The smeared homogeneous generator is simply

\[
\boxed{H[N]=N(t)C.}
\]

At equal time,

\[
\boxed{
\{H[N],H[M]\}=NM\{C,C\}=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is not the full hypersurface-deformation algebra; the spatial derivative term that carries the structure metric has been removed by homogeneity.

Therefore any smooth deformation

\[
\boxed{C\to C+\Delta C}
\]

still has vanishing self-bracket with itself. Additional regularity/DOF conditions may constrain `Delta C`, but **closure of the single homogeneous scalar constraint does not**.

Status: `PROVED_HERE`.

---

## 2. Arbitrary first nonlinear homogeneous source coefficient

Near a common weak-field/homogeneous background, write the two matter combinations schematically as

\[
\rho_D:=\rho_+-\rho_-,
\qquad
\rho_S:=\rho_++\rho_-.
\]

The linear Janus requirement fixes the leading odd source normalization,

\[
\boxed{C^{(1)}_{m}\propto\rho_D.}
\]

Status: `PROVED_HERE` under the established odd physical tangent condition.

At the next order one may parameterize a homogeneous invariant correction as

\[
\boxed{
C_m
=
\rho_D
+\lambda\,\mathcal I(q,p)\rho_S
+O(3),
}
\]

where `mathcal I` is any allowed first-order homogeneous gravitational invariant and `lambda` is a coefficient.

For every `lambda`, the single homogeneous scalar constraint still obeys

\[
\{C,C\}=0.
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{REFUTED: FLRW scalar-constraint closure by itself fixes the first nonlinear Janus/Born-Janus cross-source coefficient.}
}
\]

This is independent of the detailed choice of `mathcal I`.

---

## 3. The exact radiation fold does not remove this underdetermination

The boundary-matched radiation geometry gives

\[
\boxed{
q_\pm=(u^2\pm D)\gamma.
}
\]

Status: `PROVED_HERE` from the published radiation branch.

But the previous off-shell-extension theorem showed that

\[
\mathscr J_A
=
\mathscr J_0+A\mathcal E
\]

has the same on-shell solution-space map while changing its ambient normal derivative.

Status: `PROVED_HERE`.

Residual intertwining plus anti-symplecticity makes the physical first jet rigid only after a pointwise boundary representative is fixed; it does not generate the missing full `3+1` structure function in a homogeneous truncation.

Status: `PROVED_HERE`.

Therefore the exact on-shell radiation fold cannot convert the homogeneous identity

\[
\{C,C\}=0
\]

into a prediction for `lambda`.

Status: `PROVED_HERE`.

---

## 4. Restore one spatial gradient: two scalar matter probes

To recover the first nontrivial HDA information, consider two independent scalar matter sectors

\[
(\phi_+,\pi_+),
\qquad
(\phi_-,\pi_-),
\]

with canonical brackets

\[
\{\phi_\sigma(x),\pi_{\sigma'}(y)\}
=\delta_{\sigma\sigma'}\delta(x,y).
\]

Each sector sees a physical ADM readout

\[
\boxed{
N_\sigma=N\ell_\sigma(z),
\qquad
q_{\sigma ij}=q_{\sigma ij}(z),
}
\]

and the same parent shift `beta^i`.

For the theorem below, assume the source-visible readouts are **ultralocal configuration-only functions of the parent gravitational configuration**: no parent gravitational momentum and no spatial derivatives of the parent canonical variables enter `ell_sigma` or `q_sigma`.

This is the precise class under study in Sections 4–10.

---

## 5. Matter Hamiltonian and exact self-bracket

For a minimally coupled scalar, the scalar part is

\[
\boxed{
H_\sigma[N]
=
\frac12\int d^3x\,N\ell_\sigma
\left[
\frac{\pi_\sigma^2}{\sqrt{q_\sigma}}
+\sqrt{q_\sigma}\,q_\sigma^{ij}
\partial_i\phi_\sigma\partial_j\phi_\sigma
+2\sqrt{q_\sigma}V_\sigma(\phi_\sigma)
\right].
}
\]

The matter diffeomorphism constraint is

\[
\boxed{
D_\sigma[\xi]
=
\int d^3x\,\xi^i\pi_\sigma\partial_i\phi_\sigma.
}
\]

Status: `KNOWN_THEOREM`.

Holding the gravitational readout fixed during the matter Poisson bracket,

\[
\boxed{
\{H_\sigma[N],H_\sigma[M]\}_{m_\sigma}
=
D_\sigma\!\left[
\ell_\sigma^2 q_\sigma^{ij}
(N\partial_jM-M\partial_jN)
\right].
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Proof: this is the standard scalar-field bracket with the effective smearing functions `N ell_sigma` and `M ell_sigma`. The terms containing derivatives of `ell_sigma` cancel because

\[
(N\ell)\partial_j(M\ell)
-(M\ell)\partial_j(N\ell)
=
\ell^2(N\partial_jM-M\partial_jN).
\]

---

## 6. Why the gravity-matter cross bracket does not change this coefficient in the configuration-only class

Let `H_G[N]` be the local parent gravitational scalar constraint of ADM/Cartan type.

Because the matter readouts in the present class depend on gravitational configuration but not gravitational momentum,

\[
\frac{\delta H_\sigma}{\delta p^{ij}}=0.
\]

The only gravity-matter bracket term is therefore schematically

\[
\frac{\delta H_G[N]}{\delta p^{ij}}
\frac{\delta H_\sigma[M]}{\delta q_{ij}}
-(N\leftrightarrow M).
\]

For a local first-order gravitational Hamiltonian,

\[
\frac{\delta H_G[N]}{\delta p^{ij}}
\]

is ultralocal in the lapse `N`; the matter variation is ultralocal in `M` under the present readout assumptions. Hence the antisymmetrized term is proportional to

\[
NM-MN=0.
\]

It produces no independent matter diffeomorphism term proportional to

\[
N\partial M-M\partial N.
\]

Status: `PROVED_HERE` within the stated configuration-only ultralocal class.

The gravitational Poisson bracket between two matter scalar constraints also vanishes because both are configuration-only in the gravitational variables.

Status: `PROVED_HERE`.

Thus the coefficient of each independent `D_sigma` in the total scalar bracket is exactly the one displayed in Section 5.

---

## 7. One HDA forces one deformation metric

A single parent hypersurface-deformation algebra has the form

\[
\boxed{
\{H[N],H[M]\}
=
D_{tot}\!\left[
 s^{ij}(N\partial_jM-M\partial_jN)
\right]
}
\]

up to Gauss/Lorentz constraints, where

\[
D_{tot}=D_G+D_++D_-.
\]

Status: `KNOWN_THEOREM` as the standard HDA form.

The two matter sectors are independent. At fixed gravitational data one may set one sector to zero and vary the other arbitrarily. Therefore the coefficients of `D_+` and `D_-` must separately equal the single parent structure tensor `s^{ij}`.

Hence

\[
\boxed{
\ell_+^2q_+^{ij}
=
s^{ij},
}
\]

and

\[
\boxed{
\ell_-^2q_-^{ij}
=
s^{ij}.
}

Therefore

\[
\boxed{
\ell_+^2 q_+^{ij}
=
\ell_-^2 q_-^{ij}
=
s^{ij}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the assumptions of Sections 4–6.

---

## 8. Cone/conformal universality theorem

Invert the previous relation:

\[
\boxed{
q_{\sigma ij}=\ell_\sigma^2s_{ij}.
}
\]

With the common parent shift `beta^i`, define the HDA spacetime metric

\[
\boxed{
ds_*^2
=-N^2dt^2
+s_{ij}(dx^i+\beta^idt)(dx^j+\beta^jdt).
}
\]

The two physical matter metrics are

\[
\begin{aligned}
ds_\sigma^2
&=-(N\ell_\sigma)^2dt^2
+q_{\sigma ij}(dx^i+\beta^idt)(dx^j+\beta^jdt)\\
&=\ell_\sigma^2 ds_*^2.
\end{aligned}
\]

Therefore

\[
\boxed{
g_\sigma=\ell_\sigma^2g_*.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus a single local HDA plus two independent minimal scalar sectors forces the two physical metrics to be conformal to the same deformation metric in this configuration-only class.

Consequences:

- both sectors share the same null cone;
- timelike geodesics may still differ if `ell_sigma` varies;
- a genuinely different spin-2/TT metric response cannot be encoded by the relative conformal factor alone.

Status: `PROVED_HERE`.

---

## 9. Linear odd-TT obstruction

Linearize around a common background

\[
q_{+ij}=q_{-ij}=\bar q_{ij},
\qquad
\ell_+=\ell_-=1.
\]

Let the desired physical Janus tangent be

\[
\boxed{
\delta q_{+ij}=h_{ij},
\qquad
\delta q_{-ij}=-h_{ij}.
}
\]

The cone-universality relation gives

\[
\delta q_{\sigma ij}
=2\delta\ell_\sigma\bar q_{ij}+\delta s_{ij}.
\]

Subtracting the two sectors,

\[
2h_{ij}
=
2(\delta\ell_+-\delta\ell_-)\bar q_{ij}.
\]

Therefore

\[
\boxed{
h_{ij}=(\delta\ell_+-\delta\ell_-)\bar q_{ij}.}
\]

The relative odd tangent is pure trace.

Hence

\[
\boxed{h_{ij}^{TT}=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus

\[
\boxed{
\texttt{REFUTED: a regular ultralocal configuration-only one-HDA readout realizes a nonzero odd physical TT tangent for two independent minimal matter sectors.}
}
\]

This is a first-gradient/principal-symbol obstruction and does not rely on FLRW, the historical Janus nonlinear source factors, or the 2PM common correction.

---

## 10. Relation to the earlier gauge-fiber grading

Earlier work established that a single global sign on all metric perturbations is impossible because pure gauge tangents must be even while the physical Janus tangent is odd.

The present theorem is complementary.

Even after separating gauge and physical fibers correctly, the source-visible **configuration-only** HDA principal symbol forces the relative physical metric tangent to be conformal. Therefore its TT part cannot be odd.

Status: `PROVED_HERE`.

So the problem is not merely the old gauge-sign mistake. It survives after the gauge/physical grading is corrected.

---

## 11. Relation to the 2PM momentum-dependent obstruction

The immediate escape from Section 9 is to let the physical readout depend on gravitational momentum/extrinsic curvature.

Then

\[
\frac{\delta H_m}{\delta p^{ij}}\neq0,
\]

and the gravity-matter cross bracket can contribute derivative-of-lapse terms. The cone-universality proof of Sections 6–9 no longer applies directly.

Status: `PROVED_HERE` as a scope statement.

But that is precisely the class already examined by the nonlinear 2PM/HDA analysis:

- nonlinear GR forces a common momentum-dependent response;
- the corresponding mixed two-matter bracket contains a symmetric nonlocal stress-visible kernel;
- regular pure-gravity second-class auxiliaries cannot remove it.

Status: previously `PROVED_HERE` / relevant rescue `REFUTED`.

Thus the first-gradient theorem and the 2PM theorem form a useful two-step filter:

\[
\boxed{
\begin{array}{ll}
\text{configuration-only local readout} &\Rightarrow \text{cone universality / no odd TT},\\
\text{momentum-dependent regular local readout} &\Rightarrow \text{mixed-stress 2PM/HDA obstruction}.
\end{array}
}
\]

Status: `PROVED_HERE` as a synthesis of the two conditional theorems.

---

## 12. What history dependence can and cannot do

A history/two-boundary deck can still carry nonlocal information on the solution space and need not be represented by a same-slice configuration function.

Status: `CONJECTURE` for the full nonlinear construction; explicit in several reduced benchmarks.

However, if the fundamental variational source is required to be an exact local multiplication operator on a source-rich off-shell matter space, the previously proved locality-kernel theorem forces the **source-visible derivative** of the history readout to be local/diagonal modulo a source-null tail.

Status: `PROVED_HERE`.

Therefore a nonlocal tail can organize on-shell sheet exchange without automatically providing a new source-visible principal symbol capable of evading the local HDA condition.

Status: `PROVED_HERE` under the locality/source-richness assumptions.

This does not yet exclude genuinely nonlocal fundamental matter equations or a non-additive parent constraint; those are different architectures.

---

## 13. Homogeneous nonlinear coefficient: what can actually be said

Let `lambda` denote the first nonlinear homogeneous cross-source coefficient after the linear source difference.

The present analysis yields

\[
\boxed{
\lambda\text{ is not determined by FLRW constraint closure.}
}
\]

Status: `PROVED_HERE`.

The exact radiation fold also does not determine it because it is on-shell data.

Status: `PROVED_HERE`.

The first place where a local variational completion can constrain it is the inhomogeneous HDA/principal-symbol problem.

Status: `PROVED_HERE`.

But in the regular configuration-only class, that first HDA test already forces conformal cone universality and kills the desired odd TT readout.

Status: `PROVED_HERE`.

Therefore the program cannot obtain `lambda` merely by “doing the FLRW calculation more cleverly”. A surviving theory must first specify which assumption of the local HDA no-go it relaxes.

---

## 14. New minimal fork

The current regular one-phase-space program has the following sharp fork.

### Fork A — preserve two independent minimal local matter sectors and one HDA

Then a configuration-only source-visible readout is conformal/common-cone and cannot carry the odd TT Janus tangent.

To obtain the odd TT tangent requires momentum/history structure, where the previously derived regular 2PM mixed-stress obstruction must be overcome.

Status: no successful construction currently known.

### Fork B — relax minimal/additive matter structure

Allow non-additive scalar constraints, direct effective cross terms, or matter-dependent readouts.

Then the cone-universality theorem does not apply in its present form, but own-sheet geodesics/equivalence must be rederived rather than assumed.

Status: `CONJECTURE` route.

### Fork C — relax regular local HDA

Use a genuinely nonlocal fundamental action/constraint or singular constraint conversion.

Then a new constraint algebra, Cauchy problem and stability analysis are mandatory.

Status: `CONJECTURE`, high risk.

### Fork D — retain the local one-parent dynamics but downgrade the second metric to an on-shell solution-space deck rather than a second fundamental minimal matter metric off shell

This preserves much of the Born/Janus geometry but changes the interpretation of “two sectors each minimally coupled to their own metric” at the fundamental action level.

Status: `CONJECTURE`; increasingly motivated by the no-go accumulation.

---

## 15. New frontier

The most informative next calculation is no longer purely homogeneous.

It is to test whether **Fork D** can still reproduce own-sheet geodesic motion operationally after reduction:

1. start from one local parent metric/HDA and two independent matter sectors;
2. define the second physical metric only on the reduced/on-shell solution space via the anti-symplectic boundary deck;
3. derive, rather than assume, the effective test-particle equation in the minus sector;
4. determine whether it is exactly geodesic for the deck metric, geodesic only at linear order, or necessarily acquires a nonlocal/fifth-force correction.

That test will decide whether the on-shell-deck interpretation is a genuine completion candidate or merely a solution-generating map with no independent matter-sector dynamics.