# Volume-ratio relative invariant: scalar-selective primordial instability candidate

**Date:** 2026-09-11

## Executive result

The norm-type inverse-coframe invariant `I_rel ~ tr(X^T X)` sees both the homogeneous trace mode and traceless hard-TT directions. A negative coefficient multiplying it would therefore generically make the hard relative TT block tachyonic as well.

There is, however, a sharper deck-even invariant already available from the two readout volume forms. In the spatial exponential coframe chart

\[
e_+=e_0e^X,\qquad e_-=e_0e^{-X},
\]

define

\[
\boxed{\Phi_V:=\frac16\log\frac{\sqrt{q_+}}{\sqrt{q_-}}=\frac13\operatorname{tr}X.}
\]

For isotropic `X=q I`, `Phi_V=q`; for every exactly traceless `X`, `Phi_V=0`.The square

\[
\boxed{\mathcal I_V:=\Phi_V^2}
\]

is deck-even, nonnegative and exactly blind to a pure traceless exponential coframe deformation.

**Status:** `PROVED_HERE`.

This makes `I_V` a better scalar-instability selector than the full norm `I_rel` if the completion is to avoid a primordial hard-TT mass/tachyon while still destabilizing the homogeneous relative volume mode.## 1. Comparison with the full inverse-coframe norm

At small `X`,

\[
\mathcal K=e_+^{-1}-e_-^{-1}=-2e_0^{-1}X+O(X^3).
\]

Thus the previously used norm invariant satisfies schematically

\[
\mathcal I_{rel}=\frac13\operatorname{tr}(X^TX)+O(X^4).
\]

Decompose `X=qI+X_{TT}` with `tr X_TT=0`. Then

\[
\boxed{\mathcal I_{rel}=q^2+\frac13\operatorname{tr}(X_{TT}^TX_{TT})+O(X^4).}
\]

A negative quadratic coefficient on `I_rel` therefore destabilizes both the trace and the hard traceless block unless an additional tensor structure cancels the latter.

**Status:** `PROVED_HERE` in the local exponential coframe chart.## 2. Fully four-dimensional determinant version

Let `nu_+` and `nu_-` be the positive volume densities of the two physical readout metrics in a common orientation. Their ratio

\[
r:=\nu_+/\nu_-
\]

is a scalar under the single parent Diff. Under sheet exchange `r -> r^{-1}`.

Define

\[
\boxed{\Phi_4:=\frac16\log r,\qquad \mathcal I_4:=\Phi_4^2.}
\]

In common-lapse FLRW, `r=(a_+/a_-)^3=e^{6q}`, hence `Phi_4=q` exactly.

For an exponential traceless relative metric/coframe tangent, the determinant ratio is unity, so `I_4` is exactly blind to that pure traceless block.

**Status:** `PROVED_HERE` under the common-orientation/exponential readout hypotheses.## 3. Minimal symmetric 4-density interaction

A local diagonal-Diff invariant density can be formed without a second kinetic term:

\[
\nu_0:=\sqrt r\,\nu_- = r^{-1/2}\nu_+,
\]

which is symmetric under sheet exchange. Then

\[
\boxed{S_V=\int \nu_0\,\mu(\mathcal C)\,\mathcal I_4}
\]

is deck-even if the control `C` and `mu(C)` are deck-even.

It contains no derivatives of the readout coframes. In the graph-master formulation, variation of the graph multiplier still imposes `e_sigma=E_sigma[z]`; variation of `e_sigma` merely shifts the algebraically solved graph multiplier by `delta S_V/delta e_sigma`.

Therefore this term does not by itself add a new readout canonical momentum or a second curvature kinetic sector.

**Status:** `PROVED_HERE` for the algebraic primary-rank statement. Full Dirac/HDA closure after adding `S_V` remains `OPEN`.## 4. Conditional coefficient matching to the 2007 Jacobi target

In a unit-comoving-volume FLRW reduction of `S_V`, the potential contribution is schematically

\[
H_V=N A^3\mu(A)q^2+O(q^4)
\]

on the common-lapse symmetric branch.

The exact 2007 Jacobi Hamiltonian benchmark derived in the companion note contains

\[
H^{(2)}_{2007}\supset-\frac3Aq^2.
\]

Thus this particular ADM representation matches the old coefficient if

\[
\boxed{\mu_{2007}^{(4dens)}(A)=-3A^{-4}.}
\]

**Status:** `PROVED_HERE` conditional on this density normalization; it is a benchmark matching, not a derivation from Janus or from the one-parent master.For the open FLRW slice `k=-1`,

\[
{}^{(3)}R=-6A^{-2}.
\]

Therefore the same coefficient can be written algebraically as

\[
\boxed{\mu_{2007}^{(4dens)}=-\frac1{12}({}^{(3)}R)^2.}
\]

This is intriguing because it vanishes automatically as the open universe becomes dilute and uses an even geometric control rather than an independent matter switch.

However `({}^{(3)}R)^2` is foliation dependent and contains higher **spatial** derivatives. Promoting it to the fundamental source-target action would require the existing embedding/clock structure and a new HDA/section-independence audit.

**Status:** algebraic FLRW identity `PROVED_HERE`; use as a fundamental completion term `CONJECTURE`.## 5. Linear force from the determinant potential is pure trace

Write `u=log r`, so `I_4=u^2/36`. For a variation of the plus readout alone,

\[
\delta\log\nu_+=\frac12 g_+^{\mu\nu}\delta g^+_{\mu\nu},
\qquad \delta u=\delta\log\nu_+.
\]

At the symmetric point `u=0`, the first variation of `S_V` vanishes. Its leading force is linear in `u` and proportional to `g_+^{\mu\nu}`; the minus force has the opposite sign.

Thus the new quadratic force is conformal/trace at the common point and has zero contraction with a traceless TT tangent.

**Status:** `PROVED_HERE` for constant/even `mu` at the symmetric point.## 6. Matter-minimality restriction on the switch variable

If `mu(C)` depends explicitly on either matter field in the fundamental action, variation with respect to that matter field produces an extra term from `S_V` outside its own-sheet minimal action.

Therefore strict own-sheet matter minimality requires the fundamental control `C` to be independent of `psi_+` and `psi_-`, unless the dependence is only through a nondynamical boundary/charge datum held fixed in the variational principle.

A matter-dependent `mu` may still arise **after** solving gravitational/constraint equations, but it cannot be inserted explicitly without changing the matter equations.

**Status:** `PROVED_HERE` by direct variation.

This sharply narrows the shutoff mechanism: it should come from parent geometry, an already-zero-DOF source-target variable, or a justified boundary/branch datum, not an ad hoc local matter-density switch.## 7. ADM lapse projectability in the homogeneous-linear descriptor subclass

Suppose the two readout lapses are homogeneous of degree one in the single parent lapse,

\[
N_+=\ell_+(z)N,\qquad N_-=\ell_-(z)N,
\]

with spatial readouts independent of `N` on the physical slice. Then

\[
r=\frac{N_+\sqrt{q_+}}{N_-\sqrt{q_-}}
=\frac{\ell_+\sqrt{q_+}}{\ell_-\sqrt{q_-}}
\]

is independent of the parent lapse, while

\[
\nu_0=N\sqrt{\ell_+\ell_-}\,(q_+q_-)^{1/4}d^4x.
\]

Hence `S_V` is exactly linear in the single parent lapse in this subclass.

**Status:** `PROVED_HERE`. The projective normal-velocity extension away from the physical slice requires a separate Legendre/HDA audit.## 8. Graph-rank theorem with the determinant interaction

Add `S_V[e_+,e_-]` to the existing graph block

\[
S_{graph}=\sum_\sigma\int\Lambda_\sigma\wedge(e_\sigma-\mathscr E_\sigma[z]).
\]

Variation of `Lambda_sigma` is unchanged and imposes exactly `e_sigma=mathscr E_sigma[z]`. Variation of `e_sigma` gives

\[
\Lambda_\sigma=-\tau_\sigma-\frac{\delta S_V}{\delta e_\sigma}
\]

(up to the already-existing compatibility terms). Thus the same variables are solved algebraically and the pullback of the presymplectic form gains no readout pair.

After elimination,

\[
S_{red}=S_H+S_m^+[\mathscr E_+]+S_m^-[\mathscr E_-]+S_V[\mathscr E_+,\mathscr E_-].
\]

**Status:** `PROVED_HERE` under regularity of the pre-existing graph constraints.