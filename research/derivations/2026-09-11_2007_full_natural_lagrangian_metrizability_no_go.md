# CITV-2007 full minisuperspace: no regular natural Lagrangian even with kinetic cross term

**Date:** 2026-09-11

## Executive result

The earlier no-go excluded only a diagonal natural kinetic ansatz for the exact CITV-2007 reduced system
\[
A''+Aq'^2=0,\qquad
q''+2(A'/A)q'-2A^{-3}\sinh(3q)=0.
\]
The restriction to diagonal kinetic metrics is unnecessary. The velocity-quadratic part defines an affine connection. Solving its metrizability equations gives the complete three-parameter family of compatible kinetic metrics. Requiring the remaining force to be a gradient with respect to any such metric forces every parameter to vanish. Hence no nondegenerate time-independent natural Lagrangian exists for the exact two-variable system.

**Status:** `PROVED_HERE` for the declared natural class. The published equations remain `SOURCE_JANUS`; this does not exclude constrained/lapse, explicitly time-dependent, higher-derivative, or genuinely velocity-dependent variational completions.
## 1. Connection fixed by the published equations

For coordinates `x^1=A`, `x^2=q`, the velocity terms are reproduced by the torsion-free connection
\[
\Gamma^A_{qq}=A,\qquad
\Gamma^q_{Aq}=\Gamma^q_{qA}=A^{-1},
\]
with all other Christoffel symbols zero.

Seek a regular natural Lagrangian
\[
L=\frac12G_{ij}(A,q)x'^i x'^j-U(A,q),
\]
whose Levi-Civita connection is the one above. Write
\[
G=\begin{pmatrix}E&F\\F&G_q\end{pmatrix}.
\]
Metric compatibility `nabla G=0` first gives
\[
E=E(q),\qquad F=A f(q),\qquad G_q=A^2g(q).
\]

**Status:** `PROVED_HERE` by direct solution of the `A`-derivative compatibility equations.
The `q`-derivative compatibility equations are
\[
E'=2f,\qquad g'=2f,\qquad f'=g+E.
\]
Therefore the complete compatible family is
\[
E=a e^{2q}+b e^{-2q}-\frac c2,
\]
\[
f=a e^{2q}-b e^{-2q},\qquad
g=a e^{2q}+b e^{-2q}+\frac c2.
\]
This includes the diagonal Lorentzian metric `diag(-1,A^2)` as a special case, but also every allowed kinetic cross term for this connection.

**Status:** `PROVED_HERE` by integration of the linear compatibility system.

## 2. Potential integrability kills the whole family

The non-velocity force vector in the published equations is
\[
K^A=0,\qquad K^q=-2A^{-3}\sinh(3q).
\]
For a natural Lagrangian it must satisfy `partial_i U=G_{ij}K^j`.Thus
\[
U_A=-\frac{2f}{A^2}\sinh(3q),\qquad
U_q=-\frac{2g}{A}\sinh(3q).
\]
The integrability condition `partial_q U_A=partial_A U_q` is
\[
(f'+g)\sinh(3q)+3f\cosh(3q)=0.
\]
Using `f'=g+E`, this becomes
\[
(E+2g)\sinh(3q)+3f\cosh(3q)=0.
\]
Substituting the complete metric family reduces the identity to
\[
3a e^{5q}+\frac c4 e^{3q}-3b e^{-5q}-\frac c4 e^{-3q}=0
\]
for every `q`. Linear independence of the four exponentials forces
\[
\boxed{a=b=c=0.}
\]
The only compatible multiplier is therefore the zero metric, which is degenerate.

**Status:** `PROVED_HERE`.

Hence the full old nonlinear system should be retained as a source benchmark for its odd Jacobi sign, not imported wholesale as the reduced Euler-Lagrange system of a regular one-parent natural minisuperspace.