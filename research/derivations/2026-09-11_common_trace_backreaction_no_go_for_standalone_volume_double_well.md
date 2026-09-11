# Common-trace backreaction no-go for a standalone relative-volume double well

**Date:** 2026-09-11

## Executive result

The half-density potential cleanly generates the desired relative instability, but a local derivative-free density built only from the two readout volumes cannot affect only the odd direction. Its nonzero potential value necessarily sources the common trace/volume equation.

Let
\[
\mathcal V(\nu_+,\nu_-)
\]
be a common-Diff scalar density constructed only from the two positive four-volume densities, with no external density. Density weight one implies common homogeneity
\[
\mathcal V(s\nu_+,s\nu_-)=s\,\mathcal V(\nu_+,\nu_-).
\]

**Status:** `PROVED_HERE` within this derivative-free two-volume class.
Euler homogeneity gives
\[
\boxed{\nu_+\partial_{\nu_+}\mathcal V+\nu_-\partial_{\nu_-}\mathcal V=\mathcal V.}
\]
Under a common infinitesimal conformal rescaling of both readouts, `delta g_sigma=2 epsilon g_sigma`, one has `delta nu_sigma=4 epsilon nu_sigma`, so
\[
\boxed{\delta_{common}\mathcal V=4\epsilon\,\mathcal V.}
\]
Therefore the common trace source vanishes at a configuration only if the total interaction density itself vanishes there (or is canceled by another sector).

**Status:** `PROVED_HERE`.
## Consequence for a genuine broken minimum

Normalize the symmetric branch so that
\[
\mathcal V(\nu,\nu)=0.
\]
If the symmetric point is unstable in the relative direction and a stable broken minimum at fixed common volume is lower in energy, then necessarily
\[
\mathcal V_*<0.
\]
By the homogeneity identity, the common trace variation there is nonzero:
\[
\delta_{common}\mathcal V_* = 4\epsilon\mathcal V_*\neq0.
\]
Hence a standalone two-volume double well cannot simultaneously (i) vanish on the symmetric background, (ii) stabilize at a lower broken minimum, and (iii) leave the common trace equation unchanged at that minimum.

**Status:** `PROVED_HERE` within the stated class.
For the explicit bounded candidate
\[
\mathcal V_{hd}=\kappa\nu_0[-Y+\lambda Y^2],
\]
the broken minimum has `Y_*=1/(2lambda)` and
\[
\boxed{\mathcal V_*=-\frac{\kappa\nu_0}{4\lambda}<0.}
\]
Its common trace source is therefore unavoidable.

This explains structurally the earlier inverse-variational no-go: the exact 2007 relative equation admits a `1-cosh(3q)` potential representative, but the full 2007 common equation `A''=-Aq'^2` is not reproduced by simply appending that potential to a diagonal natural kinetic `(A,q)` action.

**Status:** explicit value `PROVED_HERE`; relation to the previous no-go `PROVED_HERE` as an explanation within the same homogeneous identification.

Minimal escapes: a constrained/common sector whose reaction cancels the common trace contribution, a different parent density/localizer with zero new DOF, or abandoning exact reproduction of the old common equation while retaining only its odd Jacobi sign as a benchmark.