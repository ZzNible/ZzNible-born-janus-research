# 2007 full minisuperspace diagonal-Lagrangian no-go

**Date:** 2026-09-11

## Scope

The exact 2007 relative equation admits a clean one-field potential `1-cosh(3q)`. This note asks whether that observation can be promoted to a simple two-variable minisuperspace action for both the common scale `A` and the relative scale `q`.

The exact reduced equations are

\[
E_A:=A''+Aq'^2=0,
\qquad
E_q:=q''+2\frac{A'}Aq'-\frac2{A^3}\sinh(3q)=0.
\]

Consider the natural diagonal kinetic ansatz

\[
L=\frac12f(A)A'^2+\frac12g(A)q'^2-U(A,q),
\]

with nonzero regular `f,g` and no `A' q'` cross term.

This is an invented inverse-variational test, not a claim about the published 2007 action.## 1. The `q` equation fixes `g(A)` and the `q` dependence of `U`

The `q` Euler--Lagrange equation is

\[
g q''+g' A' q'+U_q=0.
\]

Matching the friction term in `E_q` requires

\[
\frac{g'}g=\frac2A,
\qquad\Rightarrow\qquad
\boxed{g=C A^2}
\]

with nonzero constant `C`.

Matching the force then requires

\[
\frac{U_q}{g}=-\frac2{A^3}\sinh(3q),
\]

hence

\[
\boxed{U(A,q)=-\frac{2C}{3A}\cosh(3q)+h(A).}
\]

**Status:** `PROVED_HERE`.## 2. The `A` equation is then incompatible

The `A` Euler--Lagrange equation is

\[
fA''+\frac12f'A'^2-\frac12g'q'^2+U_A=0.
\]

To be proportional to `E_A=A''+Aq'^2`, the absence of an `A'^2` term requires `f'=0`, so `f` is constant. Since `g'=2CA`, matching the `q'^2` coefficient gives

\[
-C A=fA,
\qquad\Rightarrow\qquad
\boxed{f=-C}.
\]

But then exact matching also requires `U_A=0`, whereas

\[
U_A=\frac{2C}{3A^2}\cosh(3q)+h'(A),
\]

which cannot vanish for all `q` for any function `h(A)`.

Therefore no regular Lagrangian of this diagonal natural-kinetic form reproduces both exact 2007 equations.

\[
\boxed{\texttt{REFUTED: the exact old two-scale-factor system is fully captured by simply adding the reconstructed cosh potential to a diagonal }(A,q)\texttt{ kinetic minisuperspace.}}
\]

**Status:** `PROVED_HERE` within the stated ansatz.