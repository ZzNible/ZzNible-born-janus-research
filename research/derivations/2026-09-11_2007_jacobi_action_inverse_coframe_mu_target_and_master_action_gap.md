# 2007 odd Jacobi action, inverse-coframe mu target, and master-action gap

**Date:** 2026-09-11

## Executive result

The source-audited CITV-2007 odd linearization is

\[
q''+2\frac{R'}R q'-\frac{6}{R^3}q=0,
\qquad R=vx>0.
\]

This pass asks whether that unstable sign can be represented by a healthy quadratic Hamiltonian and how it maps to the current inverse-coframe completion variable.

The answer is positive at the Jacobi level: the equation follows from a quadratic action with positive kinetic weight and negative potential Hessian. It therefore supplies a precise historical target for the coefficient of the completion invariant `I_rel=sinh^2 q`, but it does **not** derive that coefficient from the current one-parent master action.

Statuses are kept separate below.## 1. Positive integrating-factor Jacobi action

Multiplying the odd equation by `R^2` gives

\[
R^2q''+2RR'q'-\frac6R q=0
\]
or
\[
\frac d{dx}(R^2q')-\frac6R q=0.
\]

Therefore it is the Euler--Lagrange equation of

\[
\boxed{L^{(2)}_{2007}=\frac12R^2(q')^2+\frac3R q^2.}
\]

The kinetic coefficient `R^2` is strictly positive for every regular `x>0`.

**Status:** `PROVED_HERE`.## 2. Hamiltonian sign

The canonical momentum is

\[
p_q=R^2q'.
\]

The quadratic Hamiltonian is therefore

\[
\boxed{H^{(2)}_{2007}=\frac{p_q^2}{2R^2}-\frac3R q^2.}
\]

Thus the old odd Jacobi equation has, in this integrating-factor representation,

\[
A_{kin}=R^{-2}>0,\qquad B_{pot}=-6/R<0.
\]

The instability is tachyonic/background-like at the Jacobi level, not a negative-kinetic instability.

**Status:** `PROVED_HERE` for the linearized 2007 equation only. It is **not** a Dirac proof of the full 2007 two-metric theory.## 3. Map to the projective inverse-coframe invariant

For the current isotropic one-parent readouts,

\[
e_+=Ae^q I,\qquad e_-=Ae^{-q}I,
\]

the already-derived invariant is

\[
\mathcal I_{rel}=\sinh^2q=q^2+O(q^4).
\]

Hence a Hamiltonian contribution

\[
U_{rel}=\mu(R)\mathcal I_{rel}+O(\mathcal I_{rel}^2)
\]

reproduces the 2007 quadratic odd potential precisely when, in the same minisuperspace normalization,

\[
\boxed{\mu_{2007}(R)=-\frac3R.}
\]

**Status:** `PROVED_HERE` as a coefficient-matching benchmark. This is not yet a four-dimensional covariant coefficient.## 4. What the current graph master action can actually generate

After elimination of the zero-DOF readout graph, the current master action is

\[
S_{red}=S_H[z]+S_m^+[\mathscr E_+[z],\psi_+]+S_m^-[\mathscr E_-[z],\psi_-].
\]

Take a deck-fixed background with equal own-sheet matter state and a physical odd tangent `X`, with

\[
\mathscr E_\pm(X)=g_0\pm LX+\frac12\mathcal B_2(X,X)+O(X^3).
\]

Then the second variation of the two matter terms in the odd direction is

\[
\boxed{\delta_X^2(S_m^++S_m^-)=2\left[D^2S_m[LX,LX]+DS_m[\mathcal B_2(X,X)]\right]}
\]

for identical sheet functionals/states at the symmetric point.

**Status:** `PROVED_HERE` by the second chain rule and deck parity.## 5. Symmetric positive-energy barotropic matter has the opposite sign

Use the already-adopted canonical perfect-fluid benchmark

\[
H_w[N]=NP\,a^{-3w}.
\]

For two own-sheet sectors with equal positive canonical charge `P>0` at a deck-fixed symmetric state and readouts

\[
a_+=Ae^q,\qquad a_-=Ae^{-q},
\]

the direct matter scalar is

\[
H_{m,+}+H_{m,-}=2NP A^{-3w}\cosh(3wq).
\]

Hence

\[
\boxed{\partial_q^2(H_{m,+}+H_{m,-})|_{q=0}=18w^2NP A^{-3w}\ge0.}
\]

**Status:** `PROVED_HERE` under the stated positive-charge barotropic benchmark.For dust (`w=0`) the direct curvature vanishes. For radiation (`w=1/3`),

\[
\boxed{\partial_q^2H_m|_0=2NP/A>0.}
\]

Thus ordinary positive-energy own-sheet dust/radiation cannot by itself reproduce the negative 2007 odd potential coefficient. Radiation directly stabilizes this relative logarithmic direction in the bare barotropic block.

This does not yet include the common readout second jet, constraint elimination, or other variable-constants constitutive terms.

**Status:** `PROVED_HERE` with that scope.

## 6. Where a negative coefficient can still enter

On the symmetric one-parent graph, the odd quadratic coefficient schematically has three contributions:

\[
\boxed{M_{odd}^{bare}=M_H+2\{D^2S_m[LX,LX]+DS_m[\mathcal B_2(X,X)]\}.}
\]

After regular elimination of constrained normal variables,

\[
\boxed{M_{odd}^{red}=M_{odd}^{bare}-L_c^TK_c^{-1}L_c.}
\]

The second term can lower the eigenvalue when `K_c>0`.

**Status:** second-chain-rule identity `PROVED_HERE`; Schur complement `KNOWN_THEOREM`.## 7. Minimal graph master has no independent primitive `mu`

The current source-target master action contains one Holst kinetic sector, the two own-sheet matter actions, readout graph multipliers, section/localizer blocks, and compatibility auxiliaries. After solving the zero-DOF graph, no independent readout--readout potential remains.

Therefore a coefficient multiplying `I_rel` is **not a free parameter already present** in the current minimal action. It must be generated by the existing Holst/matter/readout Hessian and constraint reduction, or else introduced as a genuinely new completion term.

\[
\boxed{\texttt{REFUTED: the present graph master already contains an arbitrary primitive }\mu(C)\mathcal I_{rel}\texttt{ coefficient.}}
\]

Adding such a term may still preserve the one-pair kinetic count because it is derivative-free, but it changes the theory and must be re-audited for Diff/Lorentz covariance, HDA, hard TT propagation and QFT consistency.

**Status:** `PROVED_HERE` as an audit of the current action architecture.