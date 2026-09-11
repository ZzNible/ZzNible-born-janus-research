# Correction: half-density ACTION sign versus the CITV-2007 potential sign

**Date:** 2026-09-11

## Executive correction

A sign distinction in the previous half-density pass must be corrected before the candidate is used dynamically. The exact CITV-2007 relative equation
\[
q''+2(A'/A)q'=2A^{-3}\sinh(3q)
\]
is generated on prescribed `A` by
\[
L_q=\frac12A^2q'^2-U_{2007},
\qquad
U_{2007}=\frac{2}{3A}[1-\cosh(3q)].
\]
Therefore the interaction **added to the Lagrangian/action** is `-U_2007`, not `U_2007`.

**Status:** `PROVED_HERE`; this corrects the dynamical interpretation of the earlier candidate without changing the algebraic half-density identity.
Using `sigma=6q` and the exact identity
\[
\nu_0[\cosh(\sigma/2)-1]
=\frac12(\sqrt{\nu_+}-\sqrt{\nu_-})^2,
\]
the covariant action sign that reproduces the old unstable force is
\[
\boxed{
S_{2007\,sign}^{int}
=+\frac13\int \phi^4(\sqrt{\nu_+}-\sqrt{\nu_-})^2
}
\]
(up to the already-declared normalization convention).

In homogeneous source gauge `phi=A^-1`,
\[
L_{int}=\frac{2N}{3A}[\cosh(3q)-1].
\]
Then
\[
(A^2q')'-\frac{2}{A}\sinh(3q)=0,
\]
which is exactly the CITV-2007 relative equation.

**Status:** `PROVED_HERE`.
By contrast, the previously written action sign
\[
S\propto\int\nu_0[1-\cosh(\sigma/2)]
=-\frac12\int(\sqrt{\nu_+}-\sqrt{\nu_-})^2
\]
produces the opposite relative force and is stabilizing around `q=0` in the same kinetic convention.

Therefore:
\[
\boxed{\texttt{REFUTED: the negative half-density square inserted directly with a plus action sign reproduces the unstable CITV-2007 dynamics.}}
\]

The previous claims that the negative square is an exact algebraic representation of `U_2007` remain correct **as statements about potential energy**. They must not be conflated with the sign of the action contribution.

The bounded potential completion
\[
U_{stab}=\frac{2}{3A}[-Y+\lambda Y^2]
\]
corresponds in the Lagrangian to
\[
L_{int}=\frac{2}{3A}[Y-\lambda Y^2],
\]
so its half-density action has positive quadratic and negative quartic coefficients. Stability is assessed from `U`, not by the sign of the action density in isolation.

**Status:** `PROVED_HERE` sign bookkeeping correction.