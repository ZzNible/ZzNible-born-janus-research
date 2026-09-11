# Diagonal generalized-scale weight, HDA, and determinant-potential pass

**Date:** 2026-09-11

## Executive result

This pass tests the determinant/volume candidate rather than merely admiring its sign.

Let the two auxiliary readout coframes be `e_+`,`e_-`, with volume densities `nu_+`,`nu_-`. Define

\[
r:=\nu_+/\nu_-,\qquad \Phi:=\frac16\log r.
\]

The deck exchanges the sheets, hence `Phi -> -Phi`. The geometric-mean density

\[
\nu_0:=\sqrt{\nu_+\nu_-}
\]

is deck-even. Therefore

\[
S_V=\int \nu_0\,\mu\,\Phi^2
\]

is the minimal quadratic determinant-ratio candidate considered here.## 1. Diagonal generalized-scale covariance fixes the weight of `mu`

Assume the common generalized gauge acts isotropically on physical lengths as

\[
e_\sigma^I{}_{\mu}\mapsto \Omega\,e_\sigma^I{}_{\mu}
\]

on both sheets. This is the covariant form of the source scaling relation `c dt ~ a`: spatial and temporal physical lengths carry the same common scale weight.

Then

\[
\nu_\sigma\mapsto \Omega^4\nu_\sigma,
\qquad r\mapsto r,
\qquad \Phi\mapsto\Phi,
\qquad \nu_0\mapsto\Omega^4\nu_0.
\]

Therefore invariance of `S_V` under the surviving diagonal generalized scaling requires

\[
\boxed{\mu\mapsto\Omega^{-4}\mu.}
\]

**Status:** `PROVED_HERE` conditional on the displayed common coframe-weight realization of generalized gauge.

Thus the coupling needed to break `G_+ x G_-` to the diagonal is not allowed to be a fixed weight-zero constant if the diagonal scaling is retained.## 2. The 2007 radial scaling is exactly the required diagonal weight

On an isotropic branch `e_sigma ~ A`, the weight condition implies locally

\[
\mu(A)\propto A^{-4}
\]

in the corresponding generalized-gauge chart.

The previous Jacobi matching independently required

\[
\boxed{\mu_{2007}(A)=-3A^{-4}}
\]

for `H_V ~ A^3 mu q^2` to reproduce `-3q^2/A`.

Hence the old 2007 time dependence is not arbitrary relative to the current scale symmetry: its `A^{-4}` dependence is precisely the weight demanded by a diagonal-scale-invariant four-volume interaction.

**Status:** `PROVED_HERE` as a scaling match; identification with the physical 2007 mechanism remains `CONJECTURE`.

This fixes the functional weight, but not the sign or normalization.## 3. Manifest Diff invariance and the HDA question

At the unreduced graph-master level, `nu_0 Phi^2` is a local four-form scalar density built only from the two auxiliary readout coframes. It contains no curvature and no derivatives of `e_±`.

Consequently adding

\[
S_V[e_+,e_-]=\int \nu_0\,\mu\,\Phi^2
\]

does not modify the velocity Hessian of the parent Holst sector. It also preserves the single diagonal spacetime Diff and the single parent Lorentz group, provided `mu` is itself a legitimate diagonal-scalar/spurion of the required weight.

The graph equations remain algebraic:

\[
e_\sigma=\mathscr E_\sigma[z],
\]

while variation of `e_sigma` merely shifts the graph multipliers by `delta S_V/delta e_sigma`.

**Status:** `PROVED_HERE` for the unreduced variational rank and manifest gauge invariance.

Under regular second-class elimination, the induced reduced presymplectic form therefore contains no new readout canonical pair. The exact detailed ADM scalar bracket after elimination is not recomputed here; its first-class character follows conditionally from regular elimination of a manifestly Diff-invariant master action.

**Status:** `KNOWN_THEOREM` / constrained-system consequence under regularity; global/nonregular branches remain `OPEN`.## 4. Exact hard-TT blindness in the exponential trace split

Write the relative matrix as

\[
X=q I+X_{TT},\qquad \operatorname{tr}X_{TT}=0,
\]

and use the symmetric exponential readouts. Since `det exp X = exp tr X`, the determinant ratio depends only on `tr X`.

Thus

\[
\Phi=q
\]

on the isotropic normalization, while for a pure exponential traceless deformation

\[
\boxed{\Phi[X_{TT}]=0}
\]

exactly, not merely to first order.

Therefore `Phi^2` can generate a scalar/volume relative Hessian without introducing a primitive TT mass term in this chart.

**Status:** `PROVED_HERE` within the exponential trace/TT split. This does not yet prove that constraint elimination cannot feed the scalar term back into TT at higher order.## 5. Selector trilemma for the weight-minus-four coefficient

The coefficient cannot be chosen freely without paying a price.

1. A fixed weight-zero constant `mu` breaks the diagonal generalized scaling assumed above.
2. A primitive local dependence `mu(psi_+,psi_-)` adds direct matter Euler--Lagrange terms outside the own-sheet minimal actions.
3. A curvature-built `mu` can supply the required weight, but generally introduces additional derivatives and must be re-audited for constraint rank/HDA and higher-derivative modes.

Hence the minimal surviving possibilities are:

- `mu_eff` generated after eliminating already-existing constrained variables (Schur mechanism);
- a zero-DOF compensator/localizer carrying generalized-scale weight `-4`;
- a geometric invariant whose derivative order is shown not to add a propagating mode.

**Status:** `PROVED_HERE` as a conditional architecture trilemma.

\[
\boxed{\texttt{REFUTED: one may simply insert a constant negative determinant potential and retain all current generalized-gauge assumptions.}}
\]

The sign remains open even after the weight is fixed.