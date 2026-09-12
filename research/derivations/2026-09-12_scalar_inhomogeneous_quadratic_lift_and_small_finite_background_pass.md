# Scalar inhomogeneous quadratic lift and small finite-background PASS

**Date:** 2026-09-12

## Executive result

The inhomogeneous scalar sector was the strongest remaining local 3+1 falsifier after the exact homogeneous endpoint construction. Recombining previously proved results closes more of this gap than the current STATUS suggested.

On the neutral/common cosmological stratum, the reduced hard/subcurvature scalar family with common second-jet parameter `mu>3/2` has: (i) an everywhere invertible scalar auxiliary Hessian through the dust+radiation crossover, (ii) constant reduced kinetic signature, and (iii) no extra canonical pair. Independently, the explicit local Dirac parent theorem shows that any such reduced pseudodifferential reference-leaf readout can be represented by zero-DOF elliptic auxiliaries and has one scalar first-class constraint through `O_2`. The exact finite section-map theorem then supplies a local Diff/Lorentz-equivariant lift of the physical-slice readout without a second gauge group.

Therefore the hard scalar sector is **not** currently an HDA/DOF no-go at quadratic order. The unresolved issue is selection: the healthy parameter `mu` is not fixed by the exact homogeneous deck or by HDA closure.

A further continuity theorem extends regularity from the neutral background to a nonempty neighborhood of small but finite Janus background charges on every compact regular time interval. This is a local finite-background existence statement, not a global finite-amplitude scalar solution.## 1. Neutral hard-scalar regularity already proved

For the dust+radiation active scalar block on the hard/subcurvature patch `Lambda>1`, the stored reduced calculation gives a common-Hessian family

\[
c^{(2)}_{\mu\nu}=\mu h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu},
\qquad \mu>3/2.
\]

For all `a>0`, positive radiation weight `B`, positive dust weight `Y`, and `Lambda>0`, the lapse/shift auxiliary matrix and the enlarged algebraic auxiliary Hessian are invertible. After eliminating auxiliaries, the reduced velocity Hessian has constant one-plus/one-minus signature appropriate to the radiation+dust clock convention, with no extra gravitational scalar pair.

Status: previous `PROVED_HERE`.

The scalar transition coefficients are smooth rational functions whose only denominators are precisely the already-proved nonzero auxiliary determinants. Hence no scalar constraint pole occurs at ordinary radiation/dust equality.

Status: previous `PROVED_HERE`.## 2. Local Dirac parent upgrades the Layer-I scalar PASS

The stored local-parent theorem introduces zero-DOF elliptic auxiliaries `a^A,p_A` with

\[
p_A\approx0,\qquad \Theta_A=\mathcal L_{AB}a^B-\mathcal S_A\approx0,
\]

where `mathcal L` is invertible on the declared hard patch. These constraints are regular second-class and their graph has

\[
\iota^*\Omega_{ext}=\Omega_{Holst}+\Omega_{m,+}+\Omega_{m,-}.
\]

The Dirac-reduced scalar equals the reference-leaf scalar, and the previously computed `O_2` scalar obstruction vanishes.

Therefore

\[
\boxed{\texttt{PROVED_HERE: the healthy reduced hard-scalar family admits a one-Holst local canonical parent with one scalar first-class constraint through }O_2.}
\]

This conclusion is local on the regular nonzero-mode patch and does not assert an all-order theorem.## 3. Exact equivariant lift removes the local covariance objection

The finite section-map theorem gives, for any smooth physical-slice readout `F_sigma` on a regular section,

\[
\mathscr E_\sigma[\widehat z,Y]
=(Y^{-1})^*F_\sigma[Y^*\widehat z].
\]

Under one source Diff, with `Y->f^{-1}oY`, this transforms as one ordinary tensor readout. A principal coframe square root supplies the same one-parent Lorentz transformation. No `Diff_+ x Diff_-` or second Lorentz group is generated.

Thus the `mu>3/2` scalar physical-slice readout can be lifted locally Diff/Lorentz-equivariantly exactly in the section variable, while its elliptic reduced content is represented by zero-DOF localizers.

Status: `PROVED_HERE` as an application of the previously proved abstract lift theorem, conditional only on the same regular section/localizer hypotheses.

This still does not select `mu`; equivariance transports a chosen reduced readout, it does not determine it.## 4. Small finite-background continuation theorem

Let `p=(A,D)` denote the exact homogeneous Janus dust/radiation charge parameters and let `t` range in a compact interval `I` that stays away from turning points and singular endpoints. The exact background readouts `a_p(t),b_p(t)` depend smoothly on `p` near `p=0` on `I` by standard ODE dependence on parameters.

Let `M_aux(t,p)` be the hard-scalar auxiliary Hessian and `H_v(t,p)` the reduced velocity Hessian obtained from the same local parent/readout construction. At `p=0` and fixed `mu>3/2`, the stored theorem gives

\[
\det M_{aux}(t,0)\neq0,\qquad \det H_v(t,0)<0
\]

for every `t in I` and every fixed hard harmonic in the declared patch. By compactness of `I` and continuity of the coefficients, there exists `epsilon_I>0` such that for `|A|+|D|<epsilon_I`,

\[
\det M_{aux}(t,p)\neq0,\qquad \det H_v(t,p)<0
\]

throughout `I`.

Status: `KNOWN_THEOREM` (continuous dependence/open conditions) + `PROVED_HERE` application.

Hence the quadratic scalar constraint rank and kinetic signature persist on a nonempty small finite-amplitude neighborhood of the exact Janus background. This does **not** establish global spectral stability or arbitrary finite amplitude.## 5. Why the exact homogeneous deck does not select the hard-scalar `mu`

The exact radiation zero mode has, in the common Milne marker,

\[
a^2=t^2+D,\qquad b^2=t^2-D.
\]

Thus its homogeneous spatial-metric second common jet vanishes in the natural variable `q=a^2`. By contrast, the healthy scalar family parameter `mu` was derived on nonzero hard/subcurvature harmonics after scalar constraints and gauge variables are separated.

Therefore using the zero-mode endpoint expansion to set `mu=0` would mix two distinct reduced sectors. The old hard-scalar calculations explicitly exclude the zero/gauge modes on which the elliptic FP operator is noninvertible.

Status: `PROVED_HERE` as a scope separation.

A mode-dependent reduced second jet is allowed only if defined geometrically on the reduced cosmological stratum (e.g. via the spectral/FP decomposition) and then equivariantly lifted. It must not be inserted as a coordinate-dependent local rule on unreduced metric components.

Status: previous `PROVED_HERE` + current application.

Hence the homogeneous exact deck and hard-scalar healthy family are compatible, but the theory still lacks an independent principle selecting `mu` (or the equivalent invariant hard-scalar second fundamental form).## 6. Revised scalar frontier

The inhomogeneous scalar problem now splits into two questions.

**Existence/closure:** on the regular hard patch through quadratic order, a healthy one-pair local Dirac parent and Diff/Lorentz-equivariant lift exist. Status: `PROVED_HERE`.

**Selection/global continuation:** determine the invariant hard-scalar second jet from the same physical endpoint/Cartan/Born principle, then continue the scalar system over arbitrary finite `(A,D)`, threshold/supercurvature modes, boundaries, and nonlinear scalar interactions. Status: `OPEN`.

Therefore the scalar sector is no longer the first local `O_2` obstruction. The sharp falsifier is now whether an independently selected invariant second jet lands in the healthy regular region (such as `mu>3/2` in the current chart) and remains regular when continued beyond the small-charge neighborhood.

## Claim-status summary

- `PROVED_HERE`: healthy hard scalar readouts `mu>3/2` admit a one-Holst zero-DOF localized parent with scalar closure through `O_2`.
- `PROVED_HERE`: the exact finite section-map theorem gives a one-Diff/Lorentz equivariant lift of those physical-slice readouts.
- `PROVED_HERE`: on each compact regular time interval, rank and kinetic signature persist for sufficiently small finite exact Janus background charges.
- `PROVED_HERE`: the exact homogeneous zero-mode deck does not determine the nonzero-mode hard-scalar `mu`.
- `OPEN`: independent selection of the invariant hard-scalar second jet, arbitrary finite-amplitude scalar continuation, threshold/global/nonlinear tests.